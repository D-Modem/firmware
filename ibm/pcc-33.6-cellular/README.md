# IBM PC Card 33.6 Data/Fax cellular modem, flash update

Source: the IBM support packages `336mod01.exe`, `336mod02.exe` and `336mod03.exe` (self-extracting diskette images). The `.S37` files and `CSLPIBM.bin` come from `336mod03`. We do not keep the diskette images, because they also hold IBM DOS.

## Files

- `rom/`: firmware images: chip reads, or the flat image from an update file
- `packages/`: the original update files from the maker, as they were published

| File | Size | Content |
|---|---|---|
| `packages/336mod01.exe` | 1015446 |  |
| `packages/336mod02.exe` | 534330 |  |
| `packages/336mod03.exe` | 386670 |  |
| `packages/V34CELL.EXE` | 85860 |  |
| `packages/V34FLASH.EXE` | 97000 | The flash program. |
| `rom/ATT_3610.S37` | 4953 |  |
| `rom/ATT_3760.S37` | 3653 |  |
| `rom/CSLPIBM.S37` | 332316 | Modem image, Motorola S-records. |
| `rom/CSLPIBM.bin` | 125513 | Modem image from `CSLPIBM.S37`, as a flat binary. |
| `rom/DIA_20X.S37` | 4195 |  |
| `rom/DIA_22X.S37` | 4195 |  |
| `rom/LOADER.S37` | 3138 |  |
| `rom/MIT_3500.S37` | 4195 |  |
| `rom/MIT_4000.S37` | 4195 |  |
| `rom/MOTLITE.S37` | 4549 |  |
| `rom/NECP110.S37` | 4953 |  |
| `rom/NECP120.S37` | 4953 |  |
| `rom/NECP180.S37` | 4953 |  |
| `rom/NECP700.S37` | 4953 |  |
| `rom/NOKIA.S37` | 5100 |  |
| `rom/OKI_1145.S37` | 3653 |  |
| `rom/OKI_1150.S37` | 3653 |  |
| `rom/OKI_1300.S37` | 4862 |  |

The SHA-256 of each file is in [SHA256SUMS](SHA256SUMS).

## Notes

- The other `.S37` files are cellular phone adapter files (one for each phone maker).

## Rights

Refer to [NOTICE.md](../../NOTICE.md).
