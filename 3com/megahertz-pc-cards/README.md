# 3Com / Megahertz XJ5560, CC5560 and 3CXM556 PC Card modems, flash updates

Source: the flash update packages for the Megahertz PC Cards from the USRobotics support site (`tc110.exe`, `tc204.exe`, `TC206.EXE`, `TB01R.EXE`, `xj5560.exe`, `3cxm556.exe` and the Mac `.sit` packages).

## Files

- `rom/`: firmware images: chip reads, or the flat image from an update file
- `packages/`: the original update files from the maker, as they were published

| File | Size | Content |
|---|---|---|
| `packages/3cxm556.exe` | 939887 |  |
| `packages/TB01R.EXE` | 294967 |  |
| `packages/TC206.EXE` | 554333 |  |
| `packages/tc110.exe` | 328282 |  |
| `packages/tc204.exe` | 545270 |  |
| `packages/tc204mac.sit` | 338652 |  |
| `packages/tc206mac.sit` | 346848 |  |
| `packages/xj5560.exe` | 610296 |  |
| `rom/TB01R-image-wordswapped.bin` | 261544 | TB01R with the bytes of each word swapped. |
| `rom/TC110-image-wordswapped.bin` | 500224 | TC110 with the bytes of each word swapped. |
| `rom/tc110.bin` | 500224 | TC110 (1998-02), the 8 flash pages of `Tc110.upf` as a flat binary. The D-Modem test suite uses this file. |

The SHA-256 of each file is in [SHA256SUMS](SHA256SUMS).

## Rights

Refer to [NOTICE.md](../../NOTICE.md).
