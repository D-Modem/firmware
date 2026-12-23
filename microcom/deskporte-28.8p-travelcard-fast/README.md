# Microcom DeskPorte 28.8P and TravelCard FAST firmware

Source: the Microcom support CD of 1997 (`288P.ZIP`, `TCF.ZIP`, `TCFP.ZIP` and the FirmUp program `FIRMUP95.EXE`). We decoded the ASCII hex files into flat binaries.

## Files

- `rom/`: firmware images: chip reads, or the flat image from an update file
- `packages/`: the original update files from the maker, as they were published

| File | Size | Content |
|---|---|---|
| `packages/288P.ZIP` | 127305 |  |
| `packages/FIRMUP95.EXE` | 45708 |  |
| `packages/TCF.ZIP` | 129065 |  |
| `packages/TCFP.ZIP` | 129055 |  |
| `rom/deskporte-28.8P-M042116P.bin` | 131072 | DeskPorte 28.8P, M042116P, decoded. |
| `rom/travelcard-fast-M012315.bin` | 131072 | TravelCard FAST, M012315, decoded. |

The SHA-256 of each file is in [SHA256SUMS](SHA256SUMS).

## Rights

Refer to [NOTICE.md](../../NOTICE.md).
