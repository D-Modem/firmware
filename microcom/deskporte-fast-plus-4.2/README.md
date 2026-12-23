# Microcom DeskPorte FAST+ (28.8), firmware rev 4.2

Sydney removed U32 from the board and read it on an XGecu T48 on 2026-12-02. The chip was read more than one time and the reads agree.

## Hardware

- CPU: Zilog Z80182.
- Data pump: Rockwell RC288DPi. The pump runs from its own mask ROM. This image does not contain the pump code.
- U32: AMD Am29F010 flash (PLCC-32).

## Files

- `rom/`: firmware images: chip reads, or the flat image from an update file

| File | Size | Content |
|---|---|---|
| `rom/deskporte-fastplus-U32-rev4.2.bin` | 131072 | U32, 128 KB. |

The SHA-256 of each file is in [SHA256SUMS](SHA256SUMS).

## Photos

The [photos/](photos/) folder has photos of the modem and its board.

## Notes

- Text in the image: "MNP Class 10 Modem Rev 4.2", "V.34/V.FC", "Bootstrap Rev 1.5.1", PnP ID MNP0336.

## Rights

Refer to [NOTICE.md](../../NOTICE.md).
