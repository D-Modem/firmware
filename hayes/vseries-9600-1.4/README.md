# Hayes V-series Smartmodem 9600 (1000US), firmware 1.4

Sydney read the chips on 2026-11-23 with an XGecu programmer (Xgpro). Each chip was read more than one time and the reads agree.

## Hardware

- Controller: Z80 family with an MMU and banked ROM.
- U12: 27C512, label "HAYES (C)1989 04-00152 1.4".
- U13: AMD Am27C256 (silicon ID 0x0110), label "HAYES (C)1989 04-00153 1.4".

## Files

- `rom/`: firmware images: chip reads, or the flat image from an update file

| File | Size | Content |
|---|---|---|
| `rom/u12-27c512-64k.bin` | 65536 | U12, main program (64 KB). |
| `rom/u13-27c256-32k.bin` | 32768 | U13, second bank (32 KB). It has a Z80 debug monitor ("NMIMON>"). |

The SHA-256 of each file is in [SHA256SUMS](SHA256SUMS).

## Photos

The [photos/](photos/) folder has photos of the modem and its board.

## Notes

- U12 starts with `F3 C3 98 35` (DI, JP 3598h).
- U12 has the names AFT, HMP and V42 for the error control modes.

## Rights

Refer to [NOTICE.md](../../NOTICE.md).
