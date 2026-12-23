# Telebit T2500, firmware GF7.03

Sydney read the chips on 2026-11-19 with an XGecu programmer (Xgpro), as 27C020. Each chip was read more than one time and the reads agree.

## Hardware

- CPU: Motorola 68000 (16-bit bus).
- Two 32-pin DIP ROMs, labels "GF7.03 EVEN" and "GF7.03 ODD". The chips are probably mask ROMs.

## Files

- `rom/`: firmware images: chip reads, or the flat image from an update file
- `extracted/`: parts that we cut or decoded from the images (for example DSP programs)

| File | Size | Content |
|---|---|---|
| `extracted/pep_tables.bin` | 5658 |  |
| `extracted/prog0_both.bin` | 2958 |  |
| `extracted/prog1_dspA_pep.bin` | 7870 |  |
| `extracted/prog1_dspB_pep.bin` | 8186 |  |
| `extracted/prog2_dspB.bin` | 1346 |  |
| `extracted/prog3_both.bin` | 1024 |  |
| `extracted/prog4_both.bin` | 3114 |  |
| `extracted/prog5_both.bin` | 4644 |  |
| `rom/t2500-gf7.03-combined-256k.bin` | 262144 | EVEN low half and ODD, interleaved (EVEN first). Offset 0 is CPU address 0. Use this file for disassembly. |
| `rom/t2500-gf7.03-even-27c020-read.bin` | 262144 | EVEN (high byte), raw 256 KB read. |
| `rom/t2500-gf7.03-even-high-128k.bin` | 131072 | EVEN, 0x20000 to 0x3FFFF. |
| `rom/t2500-gf7.03-even-low-128k.bin` | 131072 | EVEN, 0x00000 to 0x1FFFF. |
| `rom/t2500-gf7.03-odd-128k.bin` | 131072 | ODD, 128 KB. |
| `rom/t2500-gf7.03-odd-27c020-read.bin` | 262144 | ODD (low byte), raw 256 KB read. The two halves are equal, because the chip is 128 KB. |

The SHA-256 of each file is in [SHA256SUMS](SHA256SUMS).

## Photos

The [photos/](photos/) folder has photos of the modem and its board.

## Notes

- Reset vectors: SSP 0x00709F3A, PC 0x000010EA.
- Offset 0xCBE2 has "Copyright (c) 1985, 1986, 1987 Telebit Corporation".

## Rights

Refer to [NOTICE.md](../../NOTICE.md).
