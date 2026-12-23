# U.S. Robotics Sportster 33.6 and 56K flash updates, 1996 to 1999

Source: the `updates/archive/*ud.exe` packages in the Internet Archive mirror of ftp.usr.com. We unpacked each package with the `usrud.py` and `ihex.py` tools of the project and saved the Intel HEX data as a flat binary.

## Hardware

- One TMS320C5x-family DSP runs the controller and the data pump (probable).

## Files

- `rom/`: firmware images: chip reads, or the flat image from an update file
- `docs/`: release notes and other text from the maker

| File | Size | Content |
|---|---|---|
| `docs/INDEX.txt` | 19591 |  |
| `rom/00083907ud.bin` | 233264 |  |
| `rom/00083908ud.bin` | 232884 |  |
| `rom/00083909ud.bin` | 236458 |  |
| `rom/00084004ud.bin` | 229050 |  |
| `rom/00084005ud.bin` | 233188 |  |
| `rom/00117102ud.bin` | 285192 |  |
| `rom/00178300ud.bin` | 16384 |  |
| `rom/00178500ud.bin` | 242382 |  |
| `rom/00178600ud.bin` | 236738 |  |
| `rom/00178602ud.bin` | 237136 |  |
| `rom/00178700ud.bin` | 236656 |  |
| `rom/00178701ud.bin` | 237086 |  |
| `rom/00260500ud.bin` | 337252 |  |
| `rom/00561000ud.bin` | 245760 |  |
| `rom/00561300ud.bin` | 285192 |  |
| `rom/00568400ud.bin` | 242318 |  |
| `rom/00568602ud.bin` | 237136 |  |
| `rom/00568603ud.bin` | 238302 |  |
| `rom/00568702ud.bin` | 262144 |  |
| `rom/01166300ud.bin` | 285192 |  |
| `rom/01166301ud.bin` | 442402 |  |
| `rom/01174200ud.bin` | 285192 |  |
| `rom/01222500ud.bin` | 507900 |  |
| `rom/02166301ud.bin` | 442402 |  |
| `rom/02206800ud.bin` | 507900 |  |
| `rom/03206800ud.bin` | 507900 |  |
| `rom/04166300ud.bin` | 285192 |  |
| `rom/04166301ud.bin` | 442402 |  |
| `rom/04207600ud.bin` | 285192 |  |
| `rom/05166301ud.bin` | 442402 |  |
| `rom/05207600ud.bin` | 285192 |  |
| `rom/05231800ud.bin` | 237704 |  |
| `rom/06166300ud.bin` | 285192 |  |
| `rom/07206800ud.bin` | 507900 |  |
| `rom/10166300ud.bin` | 285192 |  |
| `rom/11111111ud.bin` | 238302 |  |
| `rom/11166300ud.bin` | 285192 |  |
| `rom/12121212ud.bin` | 238302 |  |
| `rom/12345678ug.bin` | 245760 |  |
| `rom/15206800ud.bin` | 507900 |  |
| `rom/19206800ud.bin` | 507900 |  |
| `rom/22206800ud.bin` | 507900 |  |
| `rom/22222222ud.bin` | 262144 |  |
| `rom/33207600ud.bin` | 285192 |  |
| `rom/33231800ud.bin` | 237710 |  |
| `rom/33243500ud.bin` | 285192 |  |
| `rom/45231800ud.bin` | 285192 |  |

The SHA-256 of each file is in [SHA256SUMS](SHA256SUMS).

## Notes

- `docs/INDEX.txt` gives, for each package, the HEX name, the size, the PnP name, the build date and the address ranges.
- Most images start at 0x4004 or 0x4000. The low 16 KB (boot block) is not in them. `00568702ud`, `22222222ud` and `12345678ug` cover the full 0x0-0x3FFFF.
- The six `*winud.exe` packages, `005610aud` and the five `*206800ud` packages use a format that the tools cannot unpack yet. They are not here.

## Rights

Refer to [NOTICE.md](../../NOTICE.md).
