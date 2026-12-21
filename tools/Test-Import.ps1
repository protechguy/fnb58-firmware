<#
.SYNOPSIS
    Tests Import-Release.ps1 by replaying releases the archive already has.

.DESCRIPTION
    Copies the archive to a temporary folder and rolls the copy back to before
    firmware v1.15, firmware v1.20 and UsbMeter v1.0.2. Then it runs the watcher
    and the importer against FNIRSI's live sites and checks that they rebuild the
    same files, byte for byte. Your own copy isn't touched.

    Works in Windows PowerShell 5.1 and PowerShell 7 on any OS.
#>
[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$utf8NoBom = New-Object System.Text.UTF8Encoding($false)
$copy = Join-Path ([System.IO.Path]::GetTempPath()) ('fnb58-replay-' + [guid]::NewGuid().ToString('N'))
$script:failed = 0

function Assert([bool]$Ok, [string]$What) {
    if ($Ok) { Write-Host "ok    $What" -ForegroundColor Green }
    else { Write-Host "FAIL  $What" -ForegroundColor Red; $script:failed++ }
}
function Read-Lf([string]$Path) { return [System.IO.File]::ReadAllText($Path).Replace("`r`n", "`n") }

try {
    [void](New-Item -ItemType Directory -Path $copy)
    Get-ChildItem -LiteralPath $root | Where-Object { $_.Name -ne '.git' } | Copy-Item -Destination $copy -Recurse

    # Roll the copy back.
    $gone = 'FNB58-firmware-v1.15', 'FNB58-firmware-v1.20', 'UsbMeter-software-v1.0.2.zip'
    foreach ($name in $gone) { Remove-Item -LiteralPath (Join-Path $copy $name) -Recurse -Force }
    $snapshotPath = Join-Path $copy 'tools/fnirsi-watch.json'
    $snapshot = [System.IO.File]::ReadAllText($snapshotPath) | ConvertFrom-Json
    $kept = @($snapshot | Where-Object { $_.Version -notin '1.15', '1.20', '1.0' })
    [System.IO.File]::WriteAllText($snapshotPath, (ConvertTo-Json -InputObject $kept), $utf8NoBom)

    $readmePath = Join-Path $copy 'README.md'
    $original = (Read-Lf (Join-Path $root 'README.md')) -split "`n"
    $removedRows = '^\| \[\*\*v1\.(15|20)\*\*\]|^\| \*\*v1\.0\.2\*\*'
    $rolled = $original | Where-Object { $_ -notmatch $removedRows } | ForEach-Object {
        if ($_ -match 'badge/firmware-v|\*\*Firmware v|^The latest, v|^Get-FileHash \.|^sha256sum Fnb') { $_ -replace '1\.20', '1.14' }
        elseif ($_ -match 'badge/UsbMeter-v|\*\*UsbMeter v1\.0\.2') { $_ -replace '1\.0\.2', '0.0.9' }
        elseif ($_ -match 'badge/versions-') { $_ -replace 'versions-\d+', 'versions-1' }
        else { $_ }
    }
    # A stand-in for the previous newest UsbMeter, so its quick download row is unique.
    [System.IO.File]::WriteAllText((Join-Path $copy 'UsbMeter-software-v0.0.9.zip'), 'x', $utf8NoBom)
    [System.IO.File]::WriteAllText($readmePath, ($rolled -join "`n"), $utf8NoBom)

    # Watch, then import.
    $changesPath = Join-Path $copy 'changes.json'
    & (Join-Path $copy 'tools/Watch-Fnirsi.ps1') -ChangesPath $changesPath | Out-Null
    Assert ($LASTEXITCODE -eq 10) 'the watcher notices the missing releases'
    if ($LASTEXITCODE -ne 10) { throw "The watcher exited with $LASTEXITCODE, so there's nothing to import." }
    $out = Join-Path $copy 'out'
    & (Join-Path $copy 'tools/Import-Release.ps1') -ChangesPath $changesPath -OutDir $out

    # Same bytes as the files that were added by hand.
    $files = @(foreach ($name in $gone) { Get-ChildItem -LiteralPath (Join-Path $root $name) -Recurse -File })
    foreach ($file in $files) {
        $rel = $file.FullName.Substring($root.Length + 1) -replace '\\', '/'
        if ($rel -eq 'FNB58-firmware-v1.20/Readme.txt') { continue }   # translated by hand
        $made = Join-Path $copy $rel
        $same = (Test-Path -LiteralPath $made) -and
            (Get-FileHash -LiteralPath $made).Hash -eq (Get-FileHash -LiteralPath $file.FullName).Hash
        Assert $same "$rel is rebuilt byte for byte"
    }

    Remove-Item -LiteralPath (Join-Path $copy 'UsbMeter-software-v0.0.9.zip')
    & (Join-Path $copy 'tools/Update-Checksums.ps1') | Out-Null
    Assert ((Read-Lf (Join-Path $copy 'SHA256SUMS')) -eq (Read-Lf (Join-Path $root 'SHA256SUMS'))) 'SHA256SUMS matches'

    # Everything in the README comes back except the wording of the new rows.
    $result = (Read-Lf $readmePath) -split "`n"
    $lost = @($original | Where-Object { $_ -notmatch $removedRows -and $_ -notmatch 'badge/versions-' -and $result -cnotcontains $_ })
    Assert ($lost.Count -eq 0) "README lines are restored$(if ($lost.Count) { ': missing ' + ($lost -join ' // ') })"
    $order = @($result | ForEach-Object { if ($_ -match '^\| \[?\*{0,2}v([\d.]+)\*{0,2}.*\((?:FNB58-firmware|UsbMeter-software)') { $Matches[1] } })
    $expected = @($original | ForEach-Object { if ($_ -match '^\| \[?\*{0,2}v([\d.]+)\*{0,2}.*\((?:FNB58-firmware|UsbMeter-software)') { $Matches[1] } })
    Assert (($order -join ' ') -eq ($expected -join ' ')) "README rows are in order ($($order -join ' '))"
    $latest = @($result | Where-Object { $_ -match '^\|.*!\[latest\]' })
    Assert ($latest.Count -eq 3) 'one latest badge per table'

    $info = [System.IO.File]::ReadAllText((Join-Path $out 'result.json')) | ConvertFrom-Json
    Assert ($info.Ready -and $info.Draft) 'a Chinese-only changelog makes the pull request a draft'

    if ($info.Leftover -eq 0) {
        # What the watcher compares, without fetching FNIRSI's pages again.
        $list = { param($Items) (@($Items | ForEach-Object { "$($_.Source)|$($_.Url)|$($_.Name)|$($_.Version)" }) | Sort-Object) -join "`n" }
        $saved = [System.IO.File]::ReadAllText($snapshotPath) | ConvertFrom-Json
        $listed = ([System.IO.File]::ReadAllText($changesPath) | ConvertFrom-Json).Current
        Assert ((& $list $saved) -ceq (& $list $listed)) 'the new snapshot matches what FNIRSI lists'
    } else { Write-Host "note  $($info.Leftover) current listing(s) need a person" -ForegroundColor Yellow }
} finally {
    Remove-Item -LiteralPath $copy -Recurse -Force -ErrorAction SilentlyContinue
}

if ($script:failed) { Write-Host "$($script:failed) check(s) failed." -ForegroundColor Red; exit 1 }
Write-Host 'All checks passed.' -ForegroundColor Green
exit 0
