<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/assets/hero-dark.svg">
  <img alt="FNIRSI FNB58 firmware archive: every firmware, PC app and manual, byte-identical to FNIRSI's downloads" src=".github/assets/hero-light.svg" width="100%">
</picture>

[![Checksums](https://img.shields.io/github/actions/workflow/status/protechguy/nifty-fnb58/checksums.yml?branch=main&label=checksums&style=flat-square)](https://github.com/protechguy/nifty-fnb58/actions/workflows/checksums.yml)

[3D demo](#-3d-demo) • [Buy This Now](#-buy-this-now) • [Firmware](#-firmware) • [PC software](#-pc-software) • [Manuals](#-manuals) • [Upgrade guide](#-upgrade-guide) • [FAQ](#-faq) • [Related projects](#-related-projects) • [About](#-about-this-archive)

</div>

## ⬇️ Quick download

<table>
<tr>
<td align="center" width="33%"><img src=".github/assets/icon-chip.svg" width="44" alt=""><br><b>Firmware v1.20</b><br><sub>latest · December 2026</sub><br><br><a href="FNB58-firmware-v1.20/Fnb58V1.20.ufn"><code>Fnb58V1.20.ufn</code></a></td>
<td align="center" width="33%"><img src=".github/assets/icon-app.svg" width="44" alt=""><br><b>UsbMeter v0.0.7</b><br><sub>Windows flashing and logging app</sub><br><br><a href="UsbMeter-software-v0.0.7.zip"><code>UsbMeter-software-v0.0.7.zip</code></a></td>
<td align="center" width="33%"><img src=".github/assets/icon-book.svg" width="44" alt=""><br><b>User manual v2.2</b><br><sub>English · 22 pages</sub><br><br><a href="FNB58-manual-v2.2.pdf"><code>FNB58-manual-v2.2.pdf</code></a></td>
</tr>
</table>

> [!TIP]
> New to flashing? Grab the firmware and UsbMeter v0.0.7 above, then follow the [upgrade guide](#-upgrade-guide).
>
> Already on firmware v1.20 or newer? You can use FNIRSI's new Windows PC app, **UsbMeter v1.0.2** (December 2026): [`UsbMeter-software-v1.0.2.zip`](UsbMeter-software-v1.0.2.zip). [Read this first](#-pc-software).
>
> Want to hear about new firmware? Click **Watch → Custom → Releases** at the top of this page. Every version is published as a [release](https://github.com/protechguy/nifty-fnb58/releases), and the [latest one](https://github.com/protechguy/nifty-fnb58/releases/latest) always points at the newest `.ufn`.

## 🧊 3D demo

<div align="center">

<a href="https://protechguy.github.io/nifty-fnb58/">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/assets/demo-dark.gif">
  <img alt="Rotating 3D model of the FNB58. Open the interactive 3D demo" src=".github/assets/demo-light.gif" width="560">
</picture>
</a>

</div>

Turn the tester around, press its buttons and try its menus in [the 3D demo](https://protechguy.github.io/nifty-fnb58/). It runs in your browser, on a computer or phone. The demo is unofficial: its readings are simulated and some menus are approximate.

## 🛒 Buy This Now

As an Amazon Associate I earn from qualifying purchases. The links in this section are affiliate links.

| Item | Where to buy |
|---|---|
| **FNIRSI FNB58** USB tester | [See the FNB58 on Amazon](https://link.amazon/B08gEsdPW) |
| **Screen protector** for the FNB58, soft film, 2-pack (WUNIAK) | [See the screen protector on Amazon](https://link.amazon/B0jiZVBzz) |

## 🔧 Firmware

Every `.ufn` file is byte-identical to FNIRSI's official download (checked 2026-12-20). Each folder also holds the full changelog in `Readme.txt`, and each version is a [GitHub release](https://github.com/protechguy/nifty-fnb58/releases) with the `.ufn` attached.

| Version | Released | What changed |
|---|---|---|
| [**v1.20**](FNB58-firmware-v1.20) ![latest](https://img.shields.io/badge/latest-2ea44f?style=flat-square) | 2026‑12‑04 | PD3.2 support, VOOC detection fixes, QC2/QC3 trigger fix, UFCS/VFCP and QC4/5 on the auto-detect screen, PC software link protocol ¹ |
| [**v1.15**](FNB58-firmware-v1.15) | 2026‑04‑30 | English is the default language at startup |
| [**v1.14**](FNB58-firmware-v1.14) | 2026‑04‑27 | Fixed abnormal text display |
| [**v1.13**](FNB58-firmware-v1.13) | 2026‑04‑24 | Better e-marker reading, improved battery capacity calculation |
| [**v1.11**](FNB58-firmware-v1.11) | 2025‑11‑24 | PD-AVS detection, VFCP/UFCS moved out of auto-detect, fixed auto-detect freeze |
| [**v1.03**](FNB58-firmware-v1.03) | 2025‑10‑24 | UFCS and VFCP triggering and auto-detection |
| [**v0.68**](FNB58-firmware-v0.68) | 2023‑05‑06 | Fixed temperature unit switch, curve mode unit character |
| [**v0.67**](FNB58-firmware-v0.67) | 2022‑11‑21 | Fixed "SUMSUNG" typo |
| [**v0.63**](FNB58-firmware-v0.63) | 2022‑10‑16 | More Xiaomi charger compatibility, power display on PD trigger |
| [**v0.50**](FNB58-firmware-v0.50) | 2022‑09‑06 | Fixed PD/PPS restart issue |

<sub>¹ v1.20 is so far only published on FNIRSI's Chinese site, [fnirsi.cn](https://www.fnirsi.cn/firmware.html). Its `Readme.txt` is an English translation of the original `更新日志.txt`, which is kept alongside it.</sub>

<sub>FNIRSI doesn't offer 1.00 to 1.02, 1.04 to 1.10, 1.12 or 1.16 to 1.19 for download.</sub>

> [!CAUTION]
> Avoid v1.17 if you come across it elsewhere. FNIRSI's v1.18 notes say it fixed a green screen on some devices after flashing v1.17, and neither version is available from FNIRSI.

## 💻 PC software

**UsbMeter** is FNIRSI's Windows app for flashing firmware and logging live readings. Up to v0.0.7 it's portable: unzip and run, no installer. v1.0.2 is a new app that comes as a 64-bit installer.

| Version | Built | Download | Notes |
|---|---|---|---|
| **v1.0.2** ![latest](https://img.shields.io/badge/latest-2ea44f?style=flat-square) | 2026‑12‑07 | [zip](UsbMeter-software-v1.0.2.zip) | New app for FNB48S, FNB58 and FNB-C2. 64-bit installer ² |
| **v0.0.7** | 2025‑09‑23 | [zip](UsbMeter-software-v0.0.7.zip) | Portable. FNIRSI's current release on fnirsi.com |
| v0.0.6 | 2022‑06‑29 | [zip](UsbMeter-software-v0.0.6.zip) | Portable. No longer offered by FNIRSI |

<sub>² Only on FNIRSI's Chinese site, [fnirsi.cn](https://www.fnirsi.cn/firmware.html), so far. The zip is unchanged: it holds `FnirsiUsbMeter_V1.0.2_x64.exe` and a Chinese changelog calling this the first official release of the new PC software. It reads correctly on an FNB58 running firmware v1.20, but needs that firmware first, so the upgrade guide below still uses v0.0.7.</sub>

> [!WARNING]
> UsbMeter v1.0.2 needs FNB58 firmware **v1.20** or newer, which added the protocol the new app uses. On older firmware it still connects, but the readings come out roughly 10x too high: volts, amps and even the tester's temperature, which shows several hundred degrees. Flash v1.20 with UsbMeter v0.0.7 first, using the [upgrade guide](#-upgrade-guide), then switch to v1.0.2.

> [!TIP]
> UsbMeter v1.0.2 starts in Chinese but has a full English translation built in. To switch, click the menu button (the first of the four buttons at the top right, beside minimize, maximize and close), hover over **语言** (Language) and pick **English**. The change applies immediately and is saved to `FnirsiUsbMeter.ini`. The same menu also offers Traditional Chinese, Russian, Japanese, Portuguese and Spanish.

> [!NOTE]
> Windows only. FNIRSI doesn't offer a macOS or Linux version, but there are [community tools](#-related-projects) for both.

## 📖 Manuals

| Manual | Date | Pages | Download |
|---|---|---|---|
| **v2.2** (English) ![latest](https://img.shields.io/badge/latest-2ea44f?style=flat-square) | 2022‑11 | 22 | [`FNB58-manual-v2.2.pdf`](FNB58-manual-v2.2.pdf) |
| v2 (English) | 2022‑08 | 22 | [`FNB58-manual-v2.pdf`](FNB58-manual-v2.pdf) |

<sub>The v2.2 here is the high-resolution original. FNIRSI's site currently serves the same text with heavily compressed images. The firmware upgrade steps are on page 21 of the PDF.</sub>

## 🚀 Upgrade guide

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/assets/ports-dark.svg">
  <img alt="FNB58 ports, with the USB-A plug on the left. Ends: USB-A input plug and USB-A output socket. Button edge: Micro-USB PC port next to the plug, then the left/OK/right toggle and the BACK button. Port edge: USB-C input, Micro-USB input, USB-C output and the PD communication switch" src=".github/assets/ports-light.svg" width="100%">
</picture>

> [!CAUTION]
> Keep the inputs and outputs at **28 V or less** and the PC port at **16 V or less**. Use one input and one output at a time; the PC port can be connected as well. These limits are from the manual's safety precautions.

```mermaid
flowchart LR
    A["📦 Unzip UsbMeter<br/>and run it"] --> B["⏺️ Hold the middle button<br/>and plug USB into<br/>the PC port"]
    B --> C["✅ System tab shows<br/>Operating mode: bootloader"]
    C --> D["📂 Open the<br/>.ufn file"]
    D --> E["🔄 Click upgrade<br/>and wait"]
```

1. **Unzip UsbMeter v0.0.7** anywhere on your PC and run `UsbMeter.exe`.
2. **Enter bootloader mode.** Hold down the middle button (center press of the back/forward toggle) while plugging a Micro USB cable into the port labeled **PC**, on the same edge as the buttons. The other Micro USB port, on the opposite edge, is a measuring input.
3. **Confirm the connection.** UsbMeter should detect the device. On the **System** tab, check that it says `Operating mode: bootloader`.
4. **Load the firmware.** Click the open file icon (yellow folder) and pick the `.ufn` file.
5. **Flash it.** Click the upgrade icon (green recycle arrows) and wait for it to finish.

> [!WARNING]
> Don't unplug the tester while it's flashing. If an upgrade stalls partway, reconnect the cable, enter bootloader mode again and repeat from step 3.

## ❓ FAQ

<details>
<summary><b>How do I deal with PD detection loops?</b></summary>
<br>

Power the unit from the PC port (the Micro USB port on the button edge) when detecting PD. The tester then stays powered while the USB-C port cycles its voltage, which is more reliable than rebooting.

</details>

<details>
<summary><b>Which firmware should I install?</b></summary>
<br>

The latest, v1.20, unless you have a specific reason not to. Older versions are kept here so you can roll back if a newer release causes problems with your setup.

</details>

<details>
<summary><b>How do I check a download isn't corrupted?</b></summary>
<br>

Compare its SHA-256 against the [checksums](#-checksums) below. In PowerShell:

```powershell
Get-FileHash .\Fnb58V1.20.ufn
```

On Linux or macOS:

```sh
sha256sum Fnb58V1.20.ufn
```

</details>

## 🔐 Checksums

[`SHA256SUMS`](SHA256SUMS) lists the SHA-256 of every firmware, software and manual file. To check a whole clone or download at once, run one of these from the repo root:

**Windows (PowerShell)**

```powershell
Get-Content SHA256SUMS | ForEach-Object { $h, $f = $_ -split "  ", 2; if ((Get-FileHash $f).Hash -eq $h) { "OK    $f" } else { "FAIL  $f" } }
```

**Linux**

```sh
sha256sum -c SHA256SUMS
```

**macOS**

```sh
shasum -a 256 -c SHA256SUMS
```

<details>
<summary><b>Show all checksums</b></summary>

<!-- sha256sums:start -->
```text
d03b12597c7cf2640979cbe60889db20a6af9d8e563e1b28362b7a32f1042466  FNB58-firmware-v1.20/Fnb58V1.20.ufn
ac190daf5df1b9465c709845853aed1875b66e52eed665d9ba870fc3aa57826a  FNB58-firmware-v1.15/Fnb58V1.15.ufn
b7dbf6b0caeb205731d2eece7a7cd69cb7540e06f57bc81174a528dc6c54134f  FNB58-firmware-v1.14/Fnb58V1.14.ufn
05d6667a169b2caa256b88a68d23a402cbe78f7b4d871b92e057db8826062a18  FNB58-firmware-v1.13/Fnb58V1.13.ufn
a22a83cb7645da17bcde3f13b59fb3d5ed5186a1399161ef87a8ce582c039641  FNB58-firmware-v1.11/Fnb58V1.11.ufn
740259481230842bfd09d347b9b1164037331a845b7adbbd56b6ea2ca31ad24c  FNB58-firmware-v1.03/Fnb58V1.03.ufn
b72c67e8a5d02b898122559db5554b6c2c86728e292de84caa3b2cd6db2a48e2  FNB58-firmware-v0.68/Fnb58V0.68.ufn
c07af5b6ce0f14202391e89e21f9be0a75408bd2d00b14d76d70fc16299ed87c  FNB58-firmware-v0.67/Fnb58V0.67.ufn
bc9e9e9bd96c0ab4007cac02c79dac0e975c517979f985fe16dbb22eb523b30a  FNB58-firmware-v0.63/Fnb58V0.63.ufn
da6f56a35dcaca093a307fa5cf74a74ea959b196e6c782a35fdd37c9381bdee7  FNB58-firmware-v0.50/Fnb58V0.50.ufn
1fecee260b004a1c3210d0ceb4974bbd0827f70034958fe670772672888c8d1b  UsbMeter-software-v1.0.2.zip
d0d8fd8098d46e956bacff3a662d8941494b8ffc3bd0fb10514a56f9e8d091b7  UsbMeter-software-v0.0.7.zip
97f5e46168be9a18decd80e014732d64916879cb4dd132e76273664b2da82670  UsbMeter-software-v0.0.6.zip
8b621cade5a43c909052e87f2509fc9e3f2ec9c5d99be77393f365d95419e487  FNB58-manual-v2.2.pdf
07d438d6abb1c2935b4a10153d1ea01eff873386d2368983d9294e84bcb3a689  FNB58-manual-v2.pdf
```
<!-- sha256sums:end -->

</details>

## 🔗 Related projects

These are separate, unofficial projects. All credit goes to their authors, and none of their files are copied here.

### Linux and Mac tools

**[dossalab/fnirsi-fnb58-firmware-update-tool](https://github.com/dossalab/fnirsi-fnb58-firmware-update-tool)** by [dossalab](https://github.com/dossalab) is a small command-line tool that flashes the `.ufn` files in this archive from Linux or macOS. You build it yourself with `make`.

> [!WARNING]
> We haven't found any reports of it flashing v1.20. One owner [flashed v1.15 from a Mac](https://github.com/dossalab/fnirsi-fnb58-firmware-update-tool/pull/10) with a fix that isn't in the tool yet, and another had [an update that never finished](https://github.com/dossalab/fnirsi-fnb58-firmware-update-tool/issues/5). If you can use a Windows PC, the [upgrade guide](#-upgrade-guide) is the safer route.

**[yeckel/OpenFNB58](https://github.com/yeckel/OpenFNB58)** by [Libor Tomsik](https://github.com/yeckel) is an open-source app for Linux, macOS and Windows. It shows live charts over USB or Bluetooth and exports to CSV and Excel. The Mac app isn't signed, so [macOS may block it](https://github.com/yeckel/OpenFNB58/issues/5) at first. It doesn't flash firmware, and its latest release (September 2026) is older than firmware v1.20.

### Monitoring and logging

These read measurements from the tester and don't flash firmware. We haven't tried them, or found any reports of them working with firmware v1.20.

| Project | What it does | Good to know |
|:--|:--|:--|
| **[pgodlews/fnirsi-fnb58-web-monitor](https://github.com/pgodlews/fnirsi-fnb58-web-monitor)** by [pgodlews](https://github.com/pgodlews) | Live charts over Bluetooth in your browser, with CSV export. Nothing to install: [open the app](https://pgodlews.github.io/fnirsi-fnb58-web-monitor/) | Chrome or Edge only. Needs the Bluetooth model |
| **[ZL1LAC/homeassistant-fnb58](https://github.com/ZL1LAC/homeassistant-fnb58)** by [ZL1LAC](https://github.com/ZL1LAC) | Adds voltage, current, power, energy and capacity to Home Assistant over Bluetooth | Needs the Bluetooth model, with its USB data connection unplugged |
| **[baryluk/fnirsi-usb-power-data-logger](https://github.com/baryluk/fnirsi-usb-power-data-logger)** by [baryluk](https://github.com/baryluk) | A Python script that logs readings over USB to a plain text file | Made for Linux. Last updated in June 2024 |
| **[didim99/usbmeter-utils](https://github.com/didim99/usbmeter-utils)** by [didim99](https://github.com/didim99) | Python scripts that convert FNIRSI's `.cfn` recordings to CSV | Based on files from FNIRSI's v0.0.6 PC software, so newer recordings may not convert |

### Replacement firmware

**[giedriuslt/fnb58-firmware](https://github.com/giedriuslt/fnb58-firmware)** by [giedriuslt](https://github.com/giedriuslt) is an open-source replacement firmware for the FNB58, written in Rust. Its features include a ripple scope, a PD sniffer and a scriptable USB console, and its [hardware notes](https://github.com/giedriuslt/fnb58-firmware/blob/master/Hardware.md) map out the tester's insides. It builds on several other projects, [credited here](https://github.com/giedriuslt/fnb58-firmware#credits).

> [!CAUTION]
> Its author warns that installing it **permanently erases FNIRSI's firmware, with no way back to stock**. The `.ufn` files in this archive won't restore it. The first install also means opening the case and shorting two pads. Read its [flashing instructions](https://github.com/giedriuslt/fnb58-firmware#flashing) first, and take questions about it to that project.

## 📁 About this archive

This is an unofficial, community-maintained archive. It isn't affiliated with FNIRSI. Files come straight from FNIRSI's official downloads and are committed unchanged.

It started as a fork of [Rhomboid/fnb58-archive](https://github.com/Rhomboid/fnb58-archive), which hasn't been updated since July 2023. This repo is actively maintained and tracks every release FNIRSI publishes. Its sibling, [protechguy/nifty-fnac-28](https://github.com/protechguy/nifty-fnac-28), does the same for the FNAC-28.

<details>
<summary><b>Repository layout</b></summary>

```text
.
├── FNB58-firmware-vX.YY/
│   ├── Fnb58VX.YY.ufn       firmware image
│   └── Readme.txt           changelog
├── UsbMeter-software-vX.Y.Z.zip
├── SHA256SUMS               checksums for every file
├── docs/
│   ├── demo/                interactive 3D demo
│   └── readme-theme/        draws the banner and ports diagram
├── tools/
│   ├── Update-Checksums.ps1 rebuilds SHA256SUMS and the README list
│   ├── Sync-Releases.ps1    publishes a GitHub release per firmware version
│   ├── Watch-Fnirsi.ps1     checks FNIRSI for new releases
│   ├── Import-Release.ps1   adds what the watcher found
│   ├── Test-Import.ps1      replays past releases to test the import
│   └── fnirsi-watch.json    what FNIRSI listed at the last update
├── FNB58-manual-v2.2.pdf
└── FNB58-manual-v2.pdf
```

</details>

<details>
<summary><b>Adding a new release</b></summary>
<br>

New firmware and UsbMeter versions normally arrive as a pull request from the release watcher, described below. Work through its *Before merging* list, then merge it. To add something by hand:

1. Add the files using the same naming: `FNB58-firmware-vX.YY/`, `UsbMeter-software-vX.Y.Z.zip` or `FNB58-manual-vX.pdf`.
2. Run the checksum script from the repo root. It works in Windows PowerShell 5.1 and PowerShell 7 on any OS.

   ```powershell
   ./tools/Update-Checksums.ps1
   ```

3. Accept the new FNIRSI listings so the release watcher stops flagging them:

   ```powershell
   ./tools/Watch-Fnirsi.ps1 -Update
   ```

4. Add the new version to the tables and the *Quick download* cards above, then commit. Once it's on `main`, the Releases workflow publishes it as a GitHub release.

Run `./tools/Update-Checksums.ps1 -Check` to verify without changing anything. It exits with code 1 if `SHA256SUMS` or the README list is out of date.

The [Checksums workflow](.github/workflows/checksums.yml) runs that same check on every push and pull request, on both Windows PowerShell 5.1 and PowerShell 7, and also runs `sha256sum -c`. A pull request that adds files without updating the checksums fails.

**Release watcher.** The [Watch FNIRSI workflow](.github/workflows/watch-fnirsi.yml) runs `tools/Watch-Fnirsi.ps1` every day. It reads FNB58 listings from FNIRSI's international download feed and its Chinese firmware list ([fnirsi.cn](https://www.fnirsi.cn/firmware.html)), which has carried releases first, and compares them with `tools/fnirsi-watch.json`. When something is new, changed or removed, `tools/Import-Release.ps1` downloads it, adds the files unchanged, updates the README, `SHA256SUMS` and the snapshot, and the workflow opens a pull request. The pull request is a draft when something needs writing first, such as a translation of a Chinese-only changelog. Closing it without merging dismisses those changes.

The script never overwrites a file in the archive. Manuals and anything it can't identify go in an issue titled *New FNIRSI FNB58 release detected* instead. So does everything else if the pull request can't be opened. That needs **Settings → Actions → General → Allow GitHub Actions to create and approve pull requests**; without it, the issue links to a prepared branch. If Issues are turned off, the run fails instead, so GitHub emails a notification. It also fails if a FNIRSI site can't be read or its layout changes, so it never goes quiet without telling you.

To run the import yourself:

```powershell
./tools/Watch-Fnirsi.ps1 -ChangesPath changes.json
./tools/Import-Release.ps1 -ChangesPath changes.json -OutDir out
```

Pull requests that touch these scripts run `./tools/Test-Import.ps1`, which rebuilds past releases from FNIRSI's sites and checks they match the archive byte for byte.

**Releases.** The [Releases workflow](.github/workflows/releases.yml) runs `tools/Sync-Releases.ps1` whenever firmware lands on `main`. It creates release `vX.YY` for any firmware folder that doesn't have one, attaches the `.ufn` and uses that version's changelog entry as the notes. The newest version is marked as latest. It won't publish a file that doesn't match `SHA256SUMS`, and on every run it checks that each published `.ufn` on GitHub still matches. Pull requests get a dry run, on Windows PowerShell 5.1 and PowerShell 7, that shows the notes it would publish. To preview it yourself, run `./tools/Sync-Releases.ps1 -DryRun`; it needs the [GitHub CLI](https://cli.github.com/).

**Artwork.** The banner, ports diagram and icons in `.github/assets/` are drawn by [`docs/readme-theme/gen.py`](docs/readme-theme/gen.py). They carry no version numbers, so a new release never needs a redraw. The rotating GIFs are recorded from the 3D demo.

**3D demo.** [`docs/demo/index.html`](docs/demo/index.html) is a single page with no dependencies, so you can also open it straight from disk. The [Demo site workflow](.github/workflows/pages.yml) publishes that folder to GitHub Pages whenever it changes on `main`. [`preview.png`](docs/demo/preview.png) is the picture that appears when someone shares the demo link.

**Dependencies.** [Dependabot](.github/dependabot.yml) opens one pull request a month when the Actions used here have new versions.

</details>

<div align="center">
<sub>Spotted a newer FNIRSI release? Open a pull request.</sub>
</div>
