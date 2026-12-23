# U.S. Robotics 56K Faxmodem 5686 (V.92), firmware 5.4.76 and 5.4.79

Source: the USR flash update files for the 5686 (`.dmf` and `.hex`).

## Files

- `rom/`: firmware images: chip reads, or the flat image from an update file
- `packages/`: the original update files from the maker, as they were published

| File | Size | Content |
|---|---|---|
| `packages/USR5686.03.04.05.06.D.E.F-v5.4.76.dmf` | 482357 |  |
| `packages/USR5686.03.04.05.06.D.E.F-v5.4.76.hex` | 482257 |  |
| `packages/USR5686F.E.D.05.04.03-v5.4.79.dmf` | 483811 |  |
| `packages/USR5686F.E.D.05.04.03-v5.4.79.hex` | 483711 |  |
| `rom/USR5686.03.04.05.06.D.E.F-v5.4.76.bin` | 254976 |  |
| `rom/USR5686.03.04.05.06.D.E.F-v5.4.76.byteswapped.bin` | 254976 |  |
| `rom/USR5686F.E.D.05.04.03-v5.4.79.bin` | 255012 |  |
| `rom/USR5686F.E.D.05.04.03-v5.4.79.byteswapped.bin` | 255012 |  |

The SHA-256 of each file is in [SHA256SUMS](SHA256SUMS).

## Notes

- The `.bin` files are the flat images. The `.byteswapped.bin` files have the two bytes of each word swapped, so the text is readable.

## Rights

Refer to [NOTICE.md](../../NOTICE.md).
