# Telebit T2500, firmware GF7.03

Sydney read the chips on 2026-11-19 with an XGecu programmer (Xgpro), as 27C020. Each chip was read more than one time and the reads agree.

## Hardware

- CPU: Motorola 68000 (16-bit bus).
- Two 32-pin DIP ROMs, labels "GF7.03 EVEN" and "GF7.03 ODD". The chips are probably mask ROMs.

## Files

| File | Size | Content |
|---|---|---|
| `rom/t2500-gf7.03-even-27c020-read.bin` | 262144 | EVEN (high byte), raw 256 KB read. |
| `rom/t2500-gf7.03-odd-27c020-read.bin` | 262144 | ODD (low byte), raw 256 KB read. The two halves are equal, because the chip is 128 KB. |
| `rom/t2500-gf7.03-even-low-128k.bin` | 131072 | EVEN, 0x00000 to 0x1FFFF. |
| `rom/t2500-gf7.03-even-high-128k.bin` | 131072 | EVEN, 0x20000 to 0x3FFFF. |
| `rom/t2500-gf7.03-odd-128k.bin` | 131072 | ODD, 128 KB. |
| `rom/t2500-gf7.03-combined-256k.bin` | 262144 | EVEN low half and ODD, interleaved (EVEN first). Offset 0 is CPU address 0. Use this file for disassembly. |

The SHA-256 of each file is in [SHA256SUMS](SHA256SUMS).

## Photos

The [photos/](photos/) folder has photos of the modem and its board.

## Notes

- Reset vectors: SSP 0x00709F3A, PC 0x000010EA.
- Offset 0xCBE2 has "Copyright (c) 1985, 1986, 1987 Telebit Corporation".

## Rights

Refer to [NOTICE.md](../../NOTICE.md).
