# ZyXEL U-1496E 6.15 M and U-1496 S+ 5.06 beta

Source: the Internet Archive items `zyxel_rom_u1496e` (U-1496E 6.15 M) and `RM506BSP_ZIP` (U-1496 S+ 5.06 beta, 1993).

## Files

- `rom/`: firmware images: chip reads, or the flat image from an update file
- `extracted/`: parts that we cut or decoded from the images (for example DSP programs)

| File | Size | Content |
|---|---|---|
| `extracted/u1496e-6.15.bin` | 262144 | 6.15 decoded into one 68000 image. |
| `extracted/u1496s-5.06b.bin` | 262144 | 5.06b decoded into one 68000 image. |
| `extracted/zyx-dsp/dspa-main.bin` | 15516 |  |
| `extracted/zyx-dsp/dspa-overlay-1eb538.bin` | 312 |  |
| `extracted/zyx-dsp/dspa-overlay-1eb670.bin` | 404 |  |
| `extracted/zyx-dsp/dspa-overlay-1eb9d6.bin` | 378 |  |
| `extracted/zyx-dsp/dspa-overlay-1ebf7a.bin` | 196 |  |
| `extracted/zyx-dsp/dspa-overlay-1ec03e.bin` | 478 |  |
| `extracted/zyx-dsp/dspa-overlay-1ec21c.bin` | 90 |  |
| `extracted/zyx-dsp/dspa-overlay-1ec276.bin` | 56 |  |
| `extracted/zyx-dsp/dspa-overlay-1ec492.bin` | 224 |  |
| `extracted/zyx-dsp/dspa-second.bin` | 7300 |  |
| `extracted/zyx-dsp/dspb-detector-1efe76.bin` | 502 |  |
| `extracted/zyx-dsp/dspb-detector-params-1ed5d8.bin` | 178 |  |
| `extracted/zyx-dsp/dspb-main.bin` | 8010 |  |
| `extracted/zyx-dsp/dspb-second.bin` | 1662 |  |
| `rom/RM506BSP.U24` | 131072 | S+ 5.06b, U24. |
| `rom/RM506BSP.U25` | 131072 | S+ 5.06b, U25. |
| `rom/TMS27C010A@DIP32_u24.BIN` | 131072 | U-1496E 6.15, U24. |
| `rom/TMS27C010A@DIP32_u25.BIN` | 131072 | U-1496E 6.15, U25. |

The SHA-256 of each file is in [SHA256SUMS](SHA256SUMS).

## Notes

- `extracted/zyx-dsp/` has the TMS320C25 programs that the 68000 loads into the two DSPs.

## Rights

Refer to [NOTICE.md](../../NOTICE.md).
