# Microcom AX/9624c, firmware rev 1.6

Sydney read the chip on 2026-11-19 with an XGecu programmer (Xgpro). The chip was read more than one time and the reads agree.

## Hardware

- CPU: NEC D70008 (Z80). The ROM is at CPU address 0x0000.
- U3: Microchip 27C256 (ID 0x29 0x8C), label "0095001 REV 1.6".

## Files

- `rom/`: firmware images: chip reads, or the flat image from an update file

| File | Size | Content |
|---|---|---|
| `rom/0095001-rev1.6-27c256.bin` | 32768 | U3, 32 KB. |

The SHA-256 of each file is in [SHA256SUMS](SHA256SUMS).

## Photos

The [photos/](photos/) folder has photos of the modem and its board.

## Notes

- This modem has MNP class 6.
- Offset 0x0000 has `DI`, five `NOP`, then `JR 0x0074`.

## Rights

Refer to [NOTICE.md](../../NOTICE.md).
