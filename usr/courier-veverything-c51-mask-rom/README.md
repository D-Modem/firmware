# U.S. Robotics Courier V.Everything (20.16 MHz board), TMS320C51 mask ROM

Source: the on-chip ROM of the TMS320C51 DSP of a 20.16 MHz Courier V.Everything board, read from the board for the courier-emu project.

## Files

- `rom/`: firmware images: chip reads, or the flat image from an update file

| File | Size | Content |
|---|---|---|
| `rom/c51-mask.rom` | 16384 | C51 mask ROM, 8K words (16 KB). It holds the DSP loader. |

The SHA-256 of each file is in [SHA256SUMS](SHA256SUMS).

## Rights

Refer to [NOTICE.md](../../NOTICE.md).
