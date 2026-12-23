# U.S. Robotics Courier HST Dual Standard, SUP0305 and DSP0529

Source: `DUAL0529.ZIP`, a public USR update for the Courier HST Dual Standard.

## Hardware

- Controller: Intel 80188.
- DSP: TMS320C25 (HST and V.32bis data pump).

## Files

- `rom/`: firmware images: chip reads, or the flat image from an update file

| File | Size | Content |
|---|---|---|
| `rom/DSP0529.HI` | 65536 | TMS320C25 program, high bytes. |
| `rom/DSP0529.LO` | 65536 | TMS320C25 program, low bytes. |
| `rom/courier-dual-DSP0529-tms320c25-words-be.bin` | 131072 | HI and LO interleaved: big-endian 16-bit words. Use this file for disassembly. |
| `rom/courier-dual-standard-SUP0305-80188.rom` | 65536 | 80188 controller, 03/05/91. |

The SHA-256 of each file is in [SHA256SUMS](SHA256SUMS).

## Rights

Refer to [NOTICE.md](../../NOTICE.md).
