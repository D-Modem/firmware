# D-Modem firmware

This repository keeps firmware that we read from the ROM, EPROM and flash chips of vintage modems. Each folder has the raw chip reads, the images that are ready for disassembly, photos of the board, and SHA-256 checksums.

We use these images to make the [D-Modem](https://github.com/D-Modem/D-Modem) soft modem interoperate with old modems, and to keep the firmware available for preservation.

| Maker | Modem | Firmware | Folder |
|---|---|---|---|
| Hayes | V-series ULTRA Smartmodem 14400 | 1.3 | [hayes/ultra-14400-1.3](hayes/ultra-14400-1.3/) |
| Hayes | V-series Smartmodem 9600 | 1.4 | [hayes/vseries-9600-1.4](hayes/vseries-9600-1.4/) |
| Microcom | AX/9624c | 1.6 | [microcom/ax-9624c-1.6](microcom/ax-9624c-1.6/) |
| Microcom | QX/12K | 1.3 | [microcom/qx-12k-1.3](microcom/qx-12k-1.3/) |
| Microcom | DeskPorte FAST+ | 4.2 | [microcom/deskporte-fast-plus-4.2](microcom/deskporte-fast-plus-4.2/) |
| Telebit | T2500 | GF7.03 | [telebit/t2500-gf7.03](telebit/t2500-gf7.03/) |
| Telebit | T3000 | LA3.00 | [telebit/t3000-la3.00](telebit/t3000-la3.00/) |
| ZyXEL | U-1496E+ | 6.13 | [zyxel/u-1496e-plus-6.13](zyxel/u-1496e-plus-6.13/) |
| Zoom | External 56K LT Voice Faxmodem | s052099g | [zoom/56k-lt-voice-s052099g](zoom/56k-lt-voice-s052099g/) |

The layout, the checksum procedure and the steps to add a new dump are in [docs/collection.md](docs/collection.md). The rights in the files are in [NOTICE.md](NOTICE.md).
