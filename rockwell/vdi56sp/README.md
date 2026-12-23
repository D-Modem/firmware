# Rockwell VDI56SP modem: K56flex 1.12AC and V.90 2.065 firmware

Source: the FlashCom update packages `Rockwell-VDI56SP-K56FLEX.zip` and `Rockwell-VDI56SP-V90.zip`. We converted the `.S37` files to flat binaries.

## Files

- `rom/`: firmware images: chip reads, or the flat image from an update file
- `docs/`: release notes and other text from the maker

| File | Size | Content |
|---|---|---|
| `docs/at-table-k56flex.txt` | 2559 |  |
| `docs/at-table-v90.txt` | 2615 |  |
| `rom/265P1715-v90.bin` | 130782 | V2.065, V.90 and K56flex. |
| `rom/BPFLV43-loader-at8000.bin` | 3249 | Flash loader, loaded at 0x8000. |
| `rom/V1120PWA-k56flex.bin` | 129500 | "MODEM V1.12AC 02-15-1998", K56flex. |

The SHA-256 of each file is in [SHA256SUMS](SHA256SUMS).

## Notes

- `docs/` has the AT command tables of the two images.

## Rights

Refer to [NOTICE.md](../../NOTICE.md).
