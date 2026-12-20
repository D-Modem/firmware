# ZyXEL U-1496E+, firmware 6.13

Sydney read the two EPROMs, U24 and U25, labels "U-1496E+ V6.13".

## Hardware

- CPU: Motorola MC68HC000P16.
- Two TMS320C25 DSPs. The CPU loads their programs into RAM.
- ZyXEL gate arrays ZX1001 and ZX1002.

## Files

| File | Size | Content |
|---|---|---|
| `rom/zyxel_u24_v6.13.bin` | 131072 | U24, 128 KB. |
| `rom/zyxel_u25_v6.13.bin` | 131072 | U25, 128 KB. |

The SHA-256 of each file is in [SHA256SUMS](SHA256SUMS).

## Photos

The [photos/](photos/) folder has photos of the modem and its board.

## Notes

- The data in the chips is encoded. It is the same encoding as the 5.06 beta images on the Internet Archive.

## Rights

Refer to [NOTICE.md](../../NOTICE.md).
