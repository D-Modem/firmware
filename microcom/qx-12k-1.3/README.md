# Microcom QX/12K (MNP Class 7), firmware rev 1.3

Sydney read the chips on 2026-12-05. The chips are Mitsubishi M5L27256K. The ID check was off, because the chips gave ID 0x0304.

## Hardware

- CPU: Zilog Z84C0006 (Z80, 6 MHz), with Z80 SIO/2 and Z8536 CIO.
- Board 04-0006703-001 rev C, 1988.
- U16: label "270000166001 REV 1.3".
- U18: label "270000167001 REV 1.3".

## Files

- `rom/`: firmware images: chip reads, or the flat image from an update file

| File | Size | Content |
|---|---|---|
| `rom/u16-27-0000166-001-rev1.3.bin` | 32768 | U16, main code. CPU address 0x0000. |
| `rom/u18-27-0000167-001-rev1.3.bin` | 32768 | U18, second bank. Only the upper half has data. It is at CPU address 0x8000. The MNP 5 and MNP 7 coders are here. |

The SHA-256 of each file is in [SHA256SUMS](SHA256SUMS).

## Photos

The [photos/](photos/) folder has photos of the modem and its board.

## Notes

- The label of each chip agrees with its position (probable: U16 is 166, U18 is 167).

## Rights

Refer to [NOTICE.md](../../NOTICE.md).
