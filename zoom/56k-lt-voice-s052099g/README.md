# Zoom External 56K LT Voice Faxmodem ("56K Dualmode"), Lucent build s052099g

Sydney supplied the file in 2026-11. The file name says EEPROM, but the file is the 256 KB program flash.

## Hardware

- Controller: Z180 class.
- Data pump: Lucent DSP16xx family. The pump mask ROM is not in this image.

## Files

- `rom/`: firmware images: chip reads, or the flat image from an update file

| File | Size | Content |
|---|---|---|
| `rom/ZOOM_56k_EEPROM.BIN` | 262144 | Program flash, 256 KB. |

The SHA-256 of each file is in [SHA256SUMS](SHA256SUMS).

## Notes

- ATI banner: `Zoom V.90 Serial s052099g -A Z207`.
- K56flex and V.90, V.80, Class 1 fax, voice.
- The flash has no user profiles and no real serial number. The PnP serial is the placeholder `12345678`.

## Rights

Refer to [NOTICE.md](../../NOTICE.md).
