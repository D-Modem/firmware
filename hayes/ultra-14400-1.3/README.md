# Hayes V-series ULTRA Smartmodem 14400 (2001US), firmware 1.3

Sydney read the chips on 2026-12-04 with an XGecu programmer (Xgpro). Each chip was read more than one time and the reads agree.

## Hardware

- Controller: Zilog Z280.
- Data pump: Phylon chip set with two TMS320C25 DSPs, on daughterboard 09-00209.
- Main ROM: U20, MX mask ROM (DIP-40), label "MX 26339 HAYES (C)1987 04-0045x V1.3 30008A", part 04-00455-13.
- DSP EPROMs: U11 "04-00471 3.14.03" and U12 "04-00472 3.14.03", AMD Am27C256 (PLCC-32).

## Files

- `rom/`: firmware images: chip reads, or the flat image from an update file

| File | Size | Content |
|---|---|---|
| `rom/phylon-u11-04-00471-hi.bin` | 32768 | U11, high byte of each TMS320C25 word. |
| `rom/phylon-u11u12-tms320c25-64k-be.bin` | 65536 | U11 and U12 interleaved: 32K words of TMS320C25 program, big-endian. Use this file for disassembly. |
| `rom/phylon-u12-04-00472-lo.bin` | 32768 | U12, low byte of each TMS320C25 word. |
| `rom/u20-04-00455-128k-programmer-order.bin` | 131072 | U20, first 128 KB, byte order as the programmer saved it. |
| `rom/u20-04-00455-128k-z280.bin` | 131072 | U20, 128 KB, two bytes of each word swapped. This is the order that the Z280 sees. Use this file for disassembly. |
| `rom/u20-04-00455-raw-27c4096-512k.bin` | 524288 | U20 read as 27C4096 (512 KB). It has four equal copies of the 128 KB ROM. |

The SHA-256 of each file is in [SHA256SUMS](SHA256SUMS).

## Photos

The [photos/](photos/) folder has photos of the modem and its board.

## Notes

- The Z280 image starts with `F3 C3 F6 06` (DI, JP 06F6h).
- The DSP program has the text "Copyright 1989 Phylon Communications USA".
- The monitor command `AT&T17` starts a Z280 debug monitor.

## Rights

Refer to [NOTICE.md](../../NOTICE.md).
