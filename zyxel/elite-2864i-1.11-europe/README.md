# ZyXEL Elite 2864I firmware 1.11, Europe (10/1995)

Source: the Internet Archive item `zyxel-elite-2864i-firmware-v111-europe` (a floppy image with an LHarc archive).

## Files

- `rom/`: firmware images: chip reads, or the flat image from an update file
- `extracted/`: parts that we cut or decoded from the images (for example DSP programs)
- `docs/`: release notes and other text from the maker

| File | Size | Content |
|---|---|---|
| `docs/2864i.mnu` | 85639 | Manual. |
| `docs/e2864i.rln` | 23523 | Release note. |
| `extracted/dspa_alt.bin` | 7300 |  |
| `extracted/dspa_main.bin` | 15492 |  |
| `extracted/dspb_alt.bin` | 1662 |  |
| `extracted/dspb_main.bin` | 7974 |  |
| `rom/e2864ie.111` | 795524 | Raw 68000-family image, 795 KB, loaded with `ATUPX`. |

The SHA-256 of each file is in [SHA256SUMS](SHA256SUMS).

## Notes

- `extracted/` has the DSP programs that the 68000 loads.

## Rights

Refer to [NOTICE.md](../../NOTICE.md).
