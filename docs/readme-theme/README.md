# README theme

The README uses the FNIRSI archive theme from [protechguy/nifty-fnac-28](https://github.com/protechguy/nifty-fnac-28/tree/main/docs/readme-theme). The guide there covers the layout, colors, wording and preview tool. This folder only holds what's specific to the FNB58.

[`gen.py`](gen.py) draws every SVG in `.github/assets/`. The two GIFs are recorded from the [3D demo](../demo/index.html). After changing it, run this from the repo root:

```sh
python3 docs/readme-theme/gen.py .
```

- **Sources.** Shape, port positions and port names are measured from the drawings on page 3 of [`FNB58-manual-v2.2.pdf`](../../FNB58-manual-v2.2.pdf) and checked against FNIRSI's product photos. The voltage limits are from its page 1. Those are the printed page numbers; they're pages 7 and 5 of the PDF.
- **Body color.** FNIRSI sells the FNB58 in black and in blue-grey. This is the blue-grey one, as the manual shows it, in place of the guide's dark body.
- **Edge views.** The USB-A plug is always on the left. That puts the screen face up in the port edge view and face down in the button edge view, which is also how the manual draws them.
- **No version numbers in the artwork.** The release import updates the README's text, never the SVGs.
- **README text the import depends on.** `tools/Import-Release.ps1` finds the firmware card, the note on the newest UsbMeter and the table rows by their exact format. If you reword them, run `./tools/Test-Import.ps1`.
