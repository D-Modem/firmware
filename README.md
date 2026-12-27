# D-Modem firmware

[![part of D-Modem suite](https://raw.githubusercontent.com/D-Modem/brand/main/badges/d-modem-suite.svg)](https://github.com/D-Modem)

This repository keeps the firmware of vintage modems in one place. Some images are chip reads that we made. The other images come from public update files. Each folder has the images, the original update files where we have them, a README and SHA-256 checksums.

We use these images to make the [D-Modem](https://github.com/D-Modem/D-Modem) soft modem interoperate with old modems, and to keep the firmware available for preservation.

## The firmware

Each row is a folder with its own README.

<!-- index:start -->
| Folder | Firmware | Source |
|---|---|---|
| [3com/megahertz-pc-cards](3com/megahertz-pc-cards/) | 3Com / Megahertz XJ5560, CC5560 and 3CXM556 PC Card modems, flash updates | public |
| [apex/mobile-plus-cellular](apex/mobile-plus-cellular/) | Apex Data Mobile Plus V.32bis and V.34 cellular modems, firmware images | public |
| [conexant/hcf-dsp-code](conexant/hcf-dsp-code/) | Rockwell / Conexant HCF modem DSP code from drivers | public |
| [elsa/microlink-336-pcqv-1.23](elsa/microlink-336-pcqv-1.23/) | ELSA MicroLink 33.6 PCQV, firmware 1.23 | public |
| [elsa/microlink-56k-basic-1.04](elsa/microlink-56k-basic-1.04/) | ELSA MicroLink 56k basic, firmware 1.04 (06/1999) | public |
| [elsa/microlink-isdn-tl-v34](elsa/microlink-isdn-tl-v34/) | ELSA MicroLink ISDN/TL V.34, firmware ROM | public |
| [hayes/ultra-14400-1.3](hayes/ultra-14400-1.3/) | Hayes V-series ULTRA Smartmodem 14400 (2001US), firmware 1.3 | chip read by us |
| [hayes/vseries-9600-1.4](hayes/vseries-9600-1.4/) | Hayes V-series Smartmodem 9600 (1000US), firmware 1.4 | chip read by us |
| [ibm/pcc-33.6-cellular](ibm/pcc-33.6-cellular/) | IBM PC Card 33.6 Data/Fax cellular modem, flash update | public |
| [microcom/ax-9624c-1.6](microcom/ax-9624c-1.6/) | Microcom AX/9624c, firmware rev 1.6 | chip read by us |
| [microcom/deskporte-28.8p-travelcard-fast](microcom/deskporte-28.8p-travelcard-fast/) | Microcom DeskPorte 28.8P and TravelCard FAST firmware | public |
| [microcom/deskporte-33.6s](microcom/deskporte-33.6s/) | Microcom DeskPorte 33.6S firmware 2.3 (Rockwell) | public |
| [microcom/deskporte-fast-plus-4.2](microcom/deskporte-fast-plus-4.2/) | Microcom DeskPorte FAST+ (28.8), firmware rev 4.2 | chip read by us |
| [microcom/isporte-4000](microcom/isporte-4000/) | Microcom 4000 Series (ISPorte) quad and octal modem code, 1995 to 1998 | public |
| [microcom/qx-12k-1.3](microcom/qx-12k-1.3/) | Microcom QX/12K (MNP Class 7), firmware rev 1.3 | chip read by us |
| [motorola/uds-v3242i](motorola/uds-v3242i/) | Motorola UDS V.3242i, EPROM reads | public |
| [philips/dng9600-12](philips/dng9600-12/) | Philips DNG9600-12 Datex-L network terminal, EPROM read | public |
| [rockwell/vdi56sp](rockwell/vdi56sp/) | Rockwell VDI56SP modem: K56flex 1.12AC and V.90 2.065 firmware | public |
| [telebit/t2500-gf7.03](telebit/t2500-gf7.03/) | Telebit T2500, firmware GF7.03 | chip read by us |
| [telebit/t3000-la3.00](telebit/t3000-la3.00/) | Telebit T3000, firmware LA3.00 | chip read by us |
| [usr/courier-3453-reads](usr/courier-3453-reads/) | U.S. Robotics Courier 56K (3453B and 3453C), firmware, boot-modem and DSP mask ROM reads | chip read by us |
| [usr/courier-3453b-2.1-2.2](usr/courier-3453b-2.1-2.2/) | U.S. Robotics Courier 56K (3453B), firmware 2.1.1 and 2.2.05 | public |
| [usr/courier-3453b-dsp-mask-rom](usr/courier-3453b-dsp-mask-rom/) | U.S. Robotics Courier 56K (3453B, 25.8048 MHz board), DSP mask ROM | chip read by us |
| [usr/courier-3453c-2.3](usr/courier-3453c-2.3/) | U.S. Robotics Courier V.Everything 56K (USR3453C), firmware 2.3.12 to 2.3.33 | public |
| [usr/courier-dual-standard-sup0305](usr/courier-dual-standard-sup0305/) | U.S. Robotics Courier HST Dual Standard, SUP0305 and DSP0529 | public |
| [usr/courier-hst-v32-u15-1990](usr/courier-hst-v32-u15-1990/) | U.S. Robotics Courier 14400 HST / V.32, ROM U15 (1990) | public |
| [usr/courier-i-modem](usr/courier-i-modem/) | U.S. Robotics Courier I-modem (ISDN) firmware updates, 1.5 to 2.7 | public |
| [usr/courier-veverything-board-reads](usr/courier-veverything-board-reads/) | U.S. Robotics Courier V.Everything, CPU flash reads of five boards and a C5x on-chip ROM read | chip read by us |
| [usr/courier-veverything-c51-mask-rom](usr/courier-veverything-c51-mask-rom/) | U.S. Robotics Courier V.Everything (20.16 MHz board), TMS320C51 mask ROM | public |
| [usr/courier-veverything-idsdl-3.02](usr/courier-veverything-idsdl-3.02/) | U.S. Robotics Courier V.Everything, ID_SDL 3.02 flash image | public |
| [usr/courier-veverything-sv20](usr/courier-veverything-sv20/) | U.S. Robotics Courier V.Everything, supervisor SV20 updates, 1996 to 1998 | public |
| [usr/legacy-usrobotics-collection](usr/legacy-usrobotics-collection/) | U.S. Robotics update collection: ID_SDL 4.01 to 4.03, Sportster and V.90 SDL packages, and related files | public |
| [usr/sportster-5686-v92](usr/sportster-5686-v92/) | U.S. Robotics 56K Faxmodem 5686 (V.92), firmware 5.4.76 and 5.4.79 | public |
| [usr/sportster-56k-updates](usr/sportster-56k-updates/) | U.S. Robotics Sportster 33.6 and 56K flash updates, 1996 to 1999 | public |
| [usr/total-control-nac](usr/total-control-nac/) | U.S. Robotics / 3Com Total Control and NETServer card firmware | public |
| [usr/usr5637-usrflash-1.2.19](usr/usr5637-usrflash-1.2.19/) | U.S. Robotics USR5637 USB V.92 modem, USRFlash 1.2.19 for Linux | public |
| [usr/usr5637-usrflash-1.2.23](usr/usr5637-usrflash-1.2.23/) | U.S. Robotics USR5637 USB V.92 modem, firmware from USRFlash 1.2.23 | public |
| [usr/usrdl-packages](usr/usrdl-packages/) | U.S. Robotics flash update packages (SDL and V.92 upgrade programs) | public |
| [zoom/56k-lt-voice-s052099g](zoom/56k-lt-voice-s052099g/) | Zoom External 56K LT Voice Faxmodem ("56K Dualmode"), Lucent build s052099g | chip read by us |
| [zyxel/elite-2864-1995](zyxel/elite-2864-1995/) | ZyXEL Elite 2864 firmware 0.03 to 1.10 and 2864I 2.00 | public |
| [zyxel/elite-2864i-1.11-europe](zyxel/elite-2864i-1.11-europe/) | ZyXEL Elite 2864I firmware 1.11, Europe (10/1995) | public |
| [zyxel/elite-2864i-v90](zyxel/elite-2864i-v90/) | ZyXEL Elite 2864I V.90 client (APCM) and server (DPCM) firmware, 1999 | public |
| [zyxel/ftp-zyxel-2014](zyxel/ftp-zyxel-2014/) | ZyXEL Elite 2864, 2864I, 2864L, U-336 and Omni 288S official firmware | public |
| [zyxel/omni-56k](zyxel/omni-56k/) | ZyXEL Omni 56K, firmware 1.10 and 2.02 (standard) | public |
| [zyxel/omni-56k-usb](zyxel/omni-56k-usb/) | ZyXEL Omni 56K USB, firmware 1.00 to 1.03 | public |
| [zyxel/u-1496e-6.15-and-s-plus-5.06b](zyxel/u-1496e-6.15-and-s-plus-5.06b/) | ZyXEL U-1496E 6.15 M and U-1496 S+ 5.06 beta | public |
| [zyxel/u-1496e-plus-6.13](zyxel/u-1496e-plus-6.13/) | ZyXEL U-1496E+, firmware 6.13 | public |
<!-- index:end -->

## Documentation

- [Collection](docs/collection.md): the layout, the checksum procedure and the steps to add a new dump
- [Documentation style](docs/STYLE.md): the rules for Simplified Technical English

## The D-Modem suite

| Repository | What it is |
| --- | --- |
| [D-Modem](https://github.com/D-Modem/D-Modem) | The open V.92 softmodem: dmodemd, libdmodem and the Asterisk, FreeSWITCH and ARI modules |
| [app](https://github.com/D-Modem/app) | The D-Modem app for Android and iOS: a dial-up modem on a SIP call |
| [gui](https://github.com/D-Modem/gui) | The D-Modem desktop app for Windows, macOS, Linux and Haiku, with the modem built in |
| [hardware](https://github.com/D-Modem/hardware) | pico-serial: RP2040 serial adapters and phone-line USB sticks |
| [login](https://github.com/D-Modem/login) | dmodem-login: the login, menu and LDAP provider for dial-up callers |
| [bbs](https://github.com/D-Modem/bbs) | A bulletin board for telnet, SSH, TN3270, TN5250 and modem callers |
| [pbx](https://github.com/D-Modem/pbx) | D-PBX: a telephone system for modems, fax, dial-up providers and bulletin boards |
| [brand](https://github.com/D-Modem/brand) | Logos, colours, type, the naming guide and the shared website theme |

## Licence

The firmware images belong to their makers and are not under a D-Modem licence. The photos are under CC BY 4.0. The scripts in `tools/` are under AGPL-3.0-only ([tools/COPYING](tools/COPYING)). [NOTICE.md](NOTICE.md) gives the details.
