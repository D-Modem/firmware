# U.S. Robotics USR5637 USB V.92 modem, firmware from USRFlash 1.2.23

Source: the USR Linux flash package USRFlash 1.2.23 (`svn1223.hex`, built 06/04/2012), converted to a flat binary.

## Hardware

- Conexant single-chip modem with an ARM controller. The DSP code is downloaded.

## Files

- `rom/`: firmware images: chip reads, or the flat image from an update file

| File | Size | Content |
|---|---|---|
| `rom/usr5637-svn1223-arm.bin` | 280004 | ARM image, 280 KB. |

The SHA-256 of each file is in [SHA256SUMS](SHA256SUMS).

## Rights

Refer to [NOTICE.md](../../NOTICE.md).
