# FNIRSI FNB58 USB Tester

This is an unofficial archive of firmware, software, and manuals for the FNIRSI FNB58 USB Tester.

This fork is actively maintained and includes every firmware version FNIRSI currently offers. It started from [Rhomboid/fnb58-archive](https://github.com/Rhomboid/fnb58-archive), which hasn't been updated since July 2023.

## Firmware versions

Every `.ufn` file below is byte-identical to the official FNIRSI download (checked 2026-12-20). Full changelogs are in each folder's `Readme.txt`.

| Version | Date | Changes | SHA-256 |
|---|---|---|---|
| [v1.15](FNB58-firmware-v1.15) | 2026-04-30 | English is the default language at startup | `ac190daf5df1b9465c709845853aed1875b66e52eed665d9ba870fc3aa57826a` |
| [v1.14](FNB58-firmware-v1.14) | 2026-04-27 | Fixed abnormal text display | `b7dbf6b0caeb205731d2eece7a7cd69cb7540e06f57bc81174a528dc6c54134f` |
| [v1.13](FNB58-firmware-v1.13) | 2026-04-24 | Better e-marker reading, improved battery capacity calculation | `05d6667a169b2caa256b88a68d23a402cbe78f7b4d871b92e057db8826062a18` |
| [v1.11](FNB58-firmware-v1.11) | 2025-11-24 | PD-AVS detection, VFCP/UFCS moved out of auto-detect, fixed auto-detect freeze | `a22a83cb7645da17bcde3f13b59fb3d5ed5186a1399161ef87a8ce582c039641` |
| [v1.03](FNB58-firmware-v1.03) | 2025-10-24 | UFCS and VFCP triggering and auto-detection | `740259481230842bfd09d347b9b1164037331a845b7adbbd56b6ea2ca31ad24c` |
| [v0.68](FNB58-firmware-v0.68) | 2023-05-06 | Fixed temperature unit switch, curve mode unit character | `b72c67e8a5d02b898122559db5554b6c2c86728e292de84caa3b2cd6db2a48e2` |
| [v0.67](FNB58-firmware-v0.67) | 2022-11-21 | Fixed "SUMSUNG" typo | `c07af5b6ce0f14202391e89e21f9be0a75408bd2d00b14d76d70fc16299ed87c` |
| [v0.63](FNB58-firmware-v0.63) | 2022-10-16 | More Xiaomi charger compatibility, power display on PD trigger | `bc9e9e9bd96c0ab4007cac02c79dac0e975c517979f985fe16dbb22eb523b30a` |
| [v0.50](FNB58-firmware-v0.50) | 2022-09-06 | Fixed PD/PPS restart issue | `da6f56a35dcaca093a307fa5cf74a74ea959b196e6c782a35fdd37c9381bdee7` |

To check a download on Windows: `Get-FileHash .\Fnb58V1.15.ufn`

## PC software (UsbMeter, Windows only)

| Version | Date | File | SHA-256 |
|---|---|---|---|
| v0.0.7 | 2025-09-23 | [UsbMeter-software-v0.0.7.zip](UsbMeter-software-v0.0.7.zip) | `d0d8fd8098d46e956bacff3a662d8941494b8ffc3bd0fb10514a56f9e8d091b7` |
| v0.0.6 | 2022-06-29 | [UsbMeter-software-v0.0.6.zip](UsbMeter-software-v0.0.6.zip) | `97f5e46168be9a18decd80e014732d64916879cb4dd132e76273664b2da82670` |

v0.0.7 is the zip FNIRSI publishes on its [software page](https://www.fnirsi.com/pages/software), unchanged. v0.0.6 is from the original archive; FNIRSI's site now offers only v0.0.7.

## Quick FAQ

### How do I upgrade the firmware?

1. Unzip the software somewhere on your PC. There is no installer, it acts like a portable application that you can place anywhere and just run.
2. Run the software, and connect a Micro USB cable to the PC.
3. Boot the FNB58 into bootloader mode: Hold down the 'middle' button (center press the back/forward toggle button) while powering the unit by plugging the Micro USB cable into the *top* port labeled PC.
4. The software should automatically recognize the device. Click on the 'System' tab, ensure that it says 'Operating mode: bootloader'.
5. Click on the 'open file' icon (yellow folder) and navigate to the .ufn file for the firmware you want to install.
6. Click the 'upgrade' icon (green recycle arrows) and wait.

### How to deal with PD detection loops?

The best way I've found is to power the unit from the PC port (top side Micro USB) when attempting to detect PD. This lets the tester remain powered while cycling the voltage of the USB C port, which seems more reliable than having to reboot.

