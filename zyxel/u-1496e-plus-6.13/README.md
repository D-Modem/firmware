# ZyXEL U-1496E+, firmware 6.13

Source: an EPROM pair (U24, U25), from the Osmocom retronetworking wiki, page Zyxel_U-1496EG (https://osmocom.org/projects/retronetworking/wiki/Zyxel_U-1496EG). The SHA-256 sums agree with the wiki attachments.

## Files

- `rom/`: firmware images: chip reads, or the flat image from an update file
- `extracted/`: parts that we cut or decoded from the images (for example DSP programs)

| File | Size | Content |
|---|---|---|
| `extracted/u1496e-6.13.bin` | 262144 | U24 and U25 decoded into one 68000 image. |
| `rom/zyxel_u24_v6.13.bin` | 131072 | U24, 128 KB. |
| `rom/zyxel_u25_v6.13.bin` | 131072 | U25, 128 KB. |

The SHA-256 of each file is in [SHA256SUMS](SHA256SUMS).

## Rights

Refer to [NOTICE.md](../../NOTICE.md).
