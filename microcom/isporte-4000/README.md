# Microcom 4000 Series (ISPorte) quad and octal modem code, 1995 to 1998

Source: `ftp.microcom.com pub/4000_series/` (Compaq Microcom), as listed in `docs/00_index.txt`.

## Hardware

- Z80182 controller with Rockwell data pumps.

## Files

- `rom/`: firmware images: chip reads, or the flat image from an update file
- `packages/`: the original update files from the maker, as they were published
- `docs/`: release notes and other text from the maker

| File | Size | Content |
|---|---|---|
| `docs/00_index.txt` | 3571 |  |
| `packages/M3211.cm4` | 308702 |  |
| `packages/M329.cm4` | 308702 |  |
| `packages/M4219.cm4` | 429568 |  |
| `packages/M5037.cm4` | 440044 |  |
| `packages/b1010.isp` | 30538 |  |
| `packages/b205.isp` | 29740 |  |
| `packages/m0852014.isp` | 312810 |  |
| `packages/m3111.isp` | 313898 |  |
| `packages/m317.isp` | 313630 |  |
| `packages/m332.cm4` | 308968 |  |
| `packages/m4110.isp` | 429304 |  |
| `packages/m4111.isp` | 429442 |  |
| `packages/m528.cm4` | 440674 |  |
| `packages/m85118.isp` | 315194 |  |
| `rom/M5037.cm4.bin` | 262144 |  |
| `rom/m3111.isp.bin` | 131072 |  |
| `rom/m4111.isp.bin` | 262144 |  |
| `rom/m85118.isp.bin` | 131072 |  |

The SHA-256 of each file is in [SHA256SUMS](SHA256SUMS).

## Notes

- `packages/` has the original S-record files. `rom/` has four of them as flat binaries.

## Rights

Refer to [NOTICE.md](../../NOTICE.md).
