# Telebit T3000, firmware LA3.00

Sydney read the chips on an XGecu T48 as AM27C020 (ID 0x01 0x97). The byte sum of each chip agrees with the checksum on its label.

## Hardware

- CPU: Motorola MC68302FE16.
- Board: ASSY 11963-01, (C) 1991.
- U4: AMD Am27C020, label "LA3.00 HIGH T3/U4 FA26 910918".
- U13: AMD Am27C020, label "LA3.00 LOW T3/U13 C535 910918".
- The 68302 loads the TMS320C25 DSP programs (V.32bis and PEP) from these EPROMs into RAM.

## Files

- `rom/`: firmware images: chip reads, or the flat image from an update file
- `extracted/`: parts that we cut or decoded from the images (for example DSP programs)

| File | Size | Content |
|---|---|---|
| `extracted/imageA_v32bis-ccitt_pm.bin` | 131072 |  |
| `extracted/imageB_pep_pm.bin` | 131072 |  |
| `extracted/imageC_selftest_pm.bin` | 131072 |  |
| `rom/T3000_LA3.00_U13_LOW.bin` | 262144 | U13, low byte (D7-D0), 256 KB. Byte sum 0xC535. |
| `rom/T3000_LA3.00_U4_HIGH.bin` | 262144 | U4, high byte (D15-D8), 256 KB. Byte sum 0xFA26. |
| `rom/T3000_LA3.00_combined.bin` | 524288 | U4 and U13 interleaved: 512 KB 68000 image, big-endian. Use this file for disassembly. |

The SHA-256 of each file is in [SHA256SUMS](SHA256SUMS).

## Photos

The [photos/](photos/) folder has photos of the modem and its board.

## Notes

- The ROM checksum routine (0x4A26A) passes on the combined image.

## Rights

Refer to [NOTICE.md](../../NOTICE.md).
