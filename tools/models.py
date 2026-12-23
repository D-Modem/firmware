# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 D-Modem Authors
"""Metadata for each modem folder. tools/readme.py makes the README.md files from this table."""

# The subfolders of a modem folder, and what each one holds.
SECTIONS = {
    "rom": "firmware images: chip reads, or the flat image from an update file",
    "packages": "the original update files from the maker, as they were published",
    "extracted": "parts that we cut or decoded from the images (for example DSP programs)",
    "docs": "release notes and other text from the maker",
    "photos": "photos of the modem",
}

MODELS = {
    "hayes/ultra-14400-1.3": {
        "title": "Hayes V-series ULTRA Smartmodem 14400 (2001US), firmware 1.3",
        "source": "Sydney read the chips on 2026-12-04 with an XGecu programmer (Xgpro). Each chip was read more than one time and the reads agree.",
        "hardware": [
            "Controller: Zilog Z280.",
            "Data pump: Phylon chip set with two TMS320C25 DSPs, on daughterboard 09-00209.",
            "Main ROM: U20, MX mask ROM (DIP-40), label \"MX 26339 HAYES (C)1987 04-0045x V1.3 30008A\", part 04-00455-13.",
            "DSP EPROMs: U11 \"04-00471 3.14.03\" and U12 \"04-00472 3.14.03\", AMD Am27C256 (PLCC-32).",
        ],
        "files": {
            "u20-04-00455-raw-27c4096-512k.bin": "U20 read as 27C4096 (512 KB). It has four equal copies of the 128 KB ROM.",
            "u20-04-00455-128k-programmer-order.bin": "U20, first 128 KB, byte order as the programmer saved it.",
            "u20-04-00455-128k-z280.bin": "U20, 128 KB, two bytes of each word swapped. This is the order that the Z280 sees. Use this file for disassembly.",
            "phylon-u11-04-00471-hi.bin": "U11, high byte of each TMS320C25 word.",
            "phylon-u12-04-00472-lo.bin": "U12, low byte of each TMS320C25 word.",
            "phylon-u11u12-tms320c25-64k-be.bin": "U11 and U12 interleaved: 32K words of TMS320C25 program, big-endian. Use this file for disassembly.",
        },
        "notes": [
            "The Z280 image starts with `F3 C3 F6 06` (DI, JP 06F6h).",
            "The DSP program has the text \"Copyright 1989 Phylon Communications USA\".",
            "The monitor command `AT&T17` starts a Z280 debug monitor.",
        ],
    },
    "hayes/vseries-9600-1.4": {
        "title": "Hayes V-series Smartmodem 9600 (1000US), firmware 1.4",
        "source": "Sydney read the chips on 2026-11-23 with an XGecu programmer (Xgpro). Each chip was read more than one time and the reads agree.",
        "hardware": [
            "Controller: Z80 family with an MMU and banked ROM.",
            "U12: 27C512, label \"HAYES (C)1989 04-00152 1.4\".",
            "U13: AMD Am27C256 (silicon ID 0x0110), label \"HAYES (C)1989 04-00153 1.4\".",
        ],
        "files": {
            "u12-27c512-64k.bin": "U12, main program (64 KB).",
            "u13-27c256-32k.bin": "U13, second bank (32 KB). It has a Z80 debug monitor (\"NMIMON>\").",
        },
        "notes": [
            "U12 starts with `F3 C3 98 35` (DI, JP 3598h).",
            "U12 has the names AFT, HMP and V42 for the error control modes.",
        ],
    },
    "microcom/ax-9624c-1.6": {
        "title": "Microcom AX/9624c, firmware rev 1.6",
        "source": "Sydney read the chip on 2026-11-19 with an XGecu programmer (Xgpro). The chip was read more than one time and the reads agree.",
        "hardware": [
            "CPU: NEC D70008 (Z80). The ROM is at CPU address 0x0000.",
            "U3: Microchip 27C256 (ID 0x29 0x8C), label \"0095001 REV 1.6\".",
        ],
        "files": {
            "0095001-rev1.6-27c256.bin": "U3, 32 KB.",
        },
        "notes": [
            "This modem has MNP class 6.",
            "Offset 0x0000 has `DI`, five `NOP`, then `JR 0x0074`.",
        ],
    },
    "microcom/qx-12k-1.3": {
        "title": "Microcom QX/12K (MNP Class 7), firmware rev 1.3",
        "source": "Sydney read the chips on 2026-12-05. The chips are Mitsubishi M5L27256K. The ID check was off, because the chips gave ID 0x0304.",
        "hardware": [
            "CPU: Zilog Z84C0006 (Z80, 6 MHz), with Z80 SIO/2 and Z8536 CIO.",
            "Board 04-0006703-001 rev C, 1988.",
            "U16: label \"270000166001 REV 1.3\".",
            "U18: label \"270000167001 REV 1.3\".",
        ],
        "files": {
            "u16-27-0000166-001-rev1.3.bin": "U16, main code. CPU address 0x0000.",
            "u18-27-0000167-001-rev1.3.bin": "U18, second bank. Only the upper half has data. It is at CPU address 0x8000. The MNP 5 and MNP 7 coders are here.",
        },
        "notes": [
            "The label of each chip agrees with its position (probable: U16 is 166, U18 is 167).",
        ],
    },
    "microcom/deskporte-fast-plus-4.2": {
        "title": "Microcom DeskPorte FAST+ (28.8), firmware rev 4.2",
        "source": "Sydney removed U32 from the board and read it on an XGecu T48 on 2026-12-02. The chip was read more than one time and the reads agree.",
        "hardware": [
            "CPU: Zilog Z80182.",
            "Data pump: Rockwell RC288DPi. The pump runs from its own mask ROM. This image does not contain the pump code.",
            "U32: AMD Am29F010 flash (PLCC-32).",
        ],
        "files": {
            "deskporte-fastplus-U32-rev4.2.bin": "U32, 128 KB.",
        },
        "notes": [
            "Text in the image: \"MNP Class 10 Modem Rev 4.2\", \"V.34/V.FC\", \"Bootstrap Rev 1.5.1\", PnP ID MNP0336.",
        ],
    },
    "telebit/t2500-gf7.03": {
        "title": "Telebit T2500, firmware GF7.03",
        "source": "Sydney read the chips on 2026-11-19 with an XGecu programmer (Xgpro), as 27C020. Each chip was read more than one time and the reads agree.",
        "hardware": [
            "CPU: Motorola 68000 (16-bit bus).",
            "Two 32-pin DIP ROMs, labels \"GF7.03 EVEN\" and \"GF7.03 ODD\". The chips are probably mask ROMs.",
        ],
        "files": {
            "t2500-gf7.03-even-27c020-read.bin": "EVEN (high byte), raw 256 KB read.",
            "t2500-gf7.03-odd-27c020-read.bin": "ODD (low byte), raw 256 KB read. The two halves are equal, because the chip is 128 KB.",
            "t2500-gf7.03-even-low-128k.bin": "EVEN, 0x00000 to 0x1FFFF.",
            "t2500-gf7.03-even-high-128k.bin": "EVEN, 0x20000 to 0x3FFFF.",
            "t2500-gf7.03-odd-128k.bin": "ODD, 128 KB.",
            "t2500-gf7.03-combined-256k.bin": "EVEN low half and ODD, interleaved (EVEN first). Offset 0 is CPU address 0. Use this file for disassembly.",
        },
        "notes": [
            "Reset vectors: SSP 0x00709F3A, PC 0x000010EA.",
            "Offset 0xCBE2 has \"Copyright (c) 1985, 1986, 1987 Telebit Corporation\".",
        ],
    },
    "telebit/t3000-la3.00": {
        "title": "Telebit T3000, firmware LA3.00",
        "source": "Sydney read the chips on an XGecu T48 as AM27C020 (ID 0x01 0x97). The byte sum of each chip agrees with the checksum on its label.",
        "hardware": [
            "CPU: Motorola MC68302FE16.",
            "Board: ASSY 11963-01, (C) 1991.",
            "U4: AMD Am27C020, label \"LA3.00 HIGH T3/U4 FA26 910918\".",
            "U13: AMD Am27C020, label \"LA3.00 LOW T3/U13 C535 910918\".",
            "The 68302 loads the TMS320C25 DSP programs (V.32bis and PEP) from these EPROMs into RAM.",
        ],
        "files": {
            "T3000_LA3.00_U4_HIGH.bin": "U4, high byte (D15-D8), 256 KB. Byte sum 0xFA26.",
            "T3000_LA3.00_U13_LOW.bin": "U13, low byte (D7-D0), 256 KB. Byte sum 0xC535.",
            "T3000_LA3.00_combined.bin": "U4 and U13 interleaved: 512 KB 68000 image, big-endian. Use this file for disassembly.",
        },
        "notes": [
            "The ROM checksum routine (0x4A26A) passes on the combined image.",
        ],
    },
    "zoom/56k-lt-voice-s052099g": {
        "title": "Zoom External 56K LT Voice Faxmodem (\"56K Dualmode\"), Lucent build s052099g",
        "source": "Sydney supplied the file in 2026-11. The file name says EEPROM, but the file is the 256 KB program flash.",
        "hardware": [
            "Controller: Z180 class.",
            "Data pump: Lucent DSP16xx family. The pump mask ROM is not in this image.",
        ],
        "files": {
            "ZOOM_56k_EEPROM.BIN": "Program flash, 256 KB.",
        },
        "notes": [
            "ATI banner: `Zoom V.90 Serial s052099g -A Z207`.",
            "K56flex and V.90, V.80, Class 1 fax, voice.",
            "The flash has no user profiles and no real serial number. The PnP serial is the placeholder `12345678`.",
        ],
    },
    'usr/sportster-56k-updates': {   'title': 'U.S. Robotics Sportster 33.6 and 56K flash updates, 1996 to 1999',
    'source': 'Source: the `updates/archive/*ud.exe` packages in the Internet Archive mirror of ftp.usr.com. '
              'We unpacked each package with the `usrud.py` and `ihex.py` tools of the project and saved the '
              'Intel HEX data as a flat binary.',
    'hardware': ['One TMS320C5x-family DSP runs the controller and the data pump (probable).'],
    'notes': [   '`docs/INDEX.txt` gives, for each package, the HEX name, the size, the PnP name, the build '
                 'date and the address ranges.',
                 'Most images start at 0x4004 or 0x4000. The low 16 KB (boot block) is not in them. '
                 '`00568702ud`, `22222222ud` and `12345678ug` cover the full 0x0-0x3FFFF.',
                 'The six `*winud.exe` packages, `005610aud` and the five `*206800ud` packages use a format '
                 'that the tools cannot unpack yet. They are not here.']},
    'usr/sportster-5686-v92': {   'title': 'U.S. Robotics 56K Faxmodem 5686 (V.92), firmware 5.4.76 and 5.4.79',
    'source': 'Source: the USR flash update files for the 5686 (`.dmf` and `.hex`).',
    'files': {},
    'notes': [   'The `.bin` files are the flat images. The `.byteswapped.bin` files have the two bytes of '
                 'each word swapped, so the text is readable.']},
    'usr/courier-veverything-sv20': {   'title': 'U.S. Robotics Courier V.Everything, supervisor SV20 updates, 1996 to 1998',
    'source': 'Source: the USR Courier flash update files (`.XMD`) and the release documents from the USR '
              'site.',
    'notes': ['`sv20-960920-v34.bin` is V.34 only. `sv20-980313-v90.bin` adds V.90.']},
    'usr/courier-veverything-idsdl-3.02': {   'title': 'U.S. Robotics Courier V.Everything, ID_SDL 3.02 flash image',
    'source': 'Source: the ID_SDL 3.02 update (`IDSDL302.XMD`) by Igor Diagilev, a modified Courier '
              'V.Everything firmware (supervisor 7.3.14, DSP 3.0.13, 06/06/98). The D-Modem test suite and '
              'courier-emu use this file.',
    'files': {'IDSDL302.ROM': 'Flash image, 512 KB.'}},
    'usr/courier-veverything-c51-mask-rom': {   'title': 'U.S. Robotics Courier V.Everything (20.16 MHz board), TMS320C51 mask ROM',
    'source': 'Source: the on-chip ROM of the TMS320C51 DSP of a 20.16 MHz Courier V.Everything board, read '
              'from the board for the courier-emu project.',
    'files': {'c51-mask.rom': 'C51 mask ROM, 8K words (16 KB). It holds the DSP loader.'}},
    'usr/courier-dual-standard-sup0305': {   'title': 'U.S. Robotics Courier HST Dual Standard, SUP0305 and DSP0529',
    'source': 'Source: `DUAL0529.ZIP`, a public USR update for the Courier HST Dual Standard.',
    'hardware': ['Controller: Intel 80188.', 'DSP: TMS320C25 (HST and V.32bis data pump).'],
    'files': {   'courier-dual-standard-SUP0305-80188.rom': '80188 controller, 03/05/91.',
                 'DSP0529.HI': 'TMS320C25 program, high bytes.',
                 'DSP0529.LO': 'TMS320C25 program, low bytes.',
                 'courier-dual-DSP0529-tms320c25-words-be.bin': 'HI and LO interleaved: big-endian 16-bit '
                                                                'words. Use this file for disassembly.'}},
    'usr/courier-hst-v32-u15-1990': {   'title': 'U.S. Robotics Courier 14400 HST / V.32, ROM U15 (1990)',
    'source': 'Source: the Osmocom retronetworking wiki, page US_Robotics_Courier_HST (https://osmocom.org/projects/retronetworking/wiki/US_Robotics_Courier_HST). The SHA-256 sum agrees with the wiki attachment.',
    'hardware': [   'Credits in the image: INT80188 (controller), TMS32025 (DSP), SIG80451 (I/O processor), '
                    'R9696DP (Rockwell data pump).'],
    'files': {'courier-hst-v32-u15-1990-80188.bin': '27C512, 64 KB, dated 06/04/90.'}},
    'usr/usr5637-usrflash-1.2.23': {   'title': 'U.S. Robotics USR5637 USB V.92 modem, firmware from USRFlash 1.2.23',
    'source': 'Source: the USR Linux flash package USRFlash 1.2.23 (`svn1223.hex`, built 06/04/2012), '
              'converted to a flat binary.',
    'hardware': ['Conexant single-chip modem with an ARM controller. The DSP code is downloaded.'],
    'files': {'usr5637-svn1223-arm.bin': 'ARM image, 280 KB.'}},
    'usr/courier-3453c-2.3': {   'title': 'U.S. Robotics Courier V.Everything 56K (USR3453C), firmware 2.3.12 to 2.3.33',
    'source': 'Source: the USR3453C firmware downloads from the USR support site, as published.',
    'hardware': [   'Controller: 80C186EB compatible (Innovasic IA186EB).',
                    'DSP: USR custom TMS320C52.',
                    'Flash: MX29F800 (1 MB).']},
    '3com/megahertz-pc-cards': {   'title': '3Com / Megahertz XJ5560, CC5560 and 3CXM556 PC Card modems, flash updates',
    'source': 'Source: the flash update packages for the Megahertz PC Cards from the USRobotics support site '
              '(`tc110.exe`, `tc204.exe`, `TC206.EXE`, `TB01R.EXE`, `xj5560.exe`, `3cxm556.exe` and the Mac '
              '`.sit` packages).',
    'files': {   'tc110.bin': 'TC110 (1998-02), the 8 flash pages of `Tc110.upf` as a flat binary. The '
                              'D-Modem test suite uses this file.',
                 'TC110-image-wordswapped.bin': 'TC110 with the bytes of each word swapped.',
                 'TB01R-image-wordswapped.bin': 'TB01R with the bytes of each word swapped.'}},
    'apex/mobile-plus-cellular': {   'title': 'Apex Data Mobile Plus V.32bis and V.34 cellular modems, firmware images',
    'source': 'Source: 11 update packages from the Wayback Machine copies of `apexdata.com/BBSFiles/` and '
              '`smartmodulartech.com/ftp/`, downloaded on 2026-11-15. We extracted 18 distinct 128 KB '
              'images.',
    'notes': ['The file name gives the model, the package and the first 8 hex digits of the SHA-256.']},
    'ibm/pcc-33.6-cellular': {   'title': 'IBM PC Card 33.6 Data/Fax cellular modem, flash update',
    'source': 'Source: the IBM support packages `336mod01.exe`, `336mod02.exe` and `336mod03.exe` '
              '(self-extracting diskette images). The `.S37` files and `CSLPIBM.bin` come from `336mod03`. '
              'We do not keep the diskette images, because they also hold IBM DOS.',
    'files': {   'CSLPIBM.bin': 'Modem image from `CSLPIBM.S37`, as a flat binary.',
                 'CSLPIBM.S37': 'Modem image, Motorola S-records.',
                 'V34FLASH.EXE': 'The flash program.'},
    'notes': ['The other `.S37` files are cellular phone adapter files (one for each phone maker).']},
    'microcom/isporte-4000': {   'title': 'Microcom 4000 Series (ISPorte) quad and octal modem code, 1995 to 1998',
    'source': 'Source: `ftp.microcom.com pub/4000_series/` (Compaq Microcom), as listed in '
              '`docs/00_index.txt`.',
    'hardware': ['Z80182 controller with Rockwell data pumps.'],
    'notes': ['`packages/` has the original S-record files. `rom/` has four of them as flat binaries.']},
    'microcom/deskporte-28.8p-travelcard-fast': {   'title': 'Microcom DeskPorte 28.8P and TravelCard FAST firmware',
    'source': 'Source: the Microcom support CD of 1997 (`288P.ZIP`, `TCF.ZIP`, `TCFP.ZIP` and the FirmUp '
              'program `FIRMUP95.EXE`). We decoded the ASCII hex files into flat binaries.',
    'files': {   'deskporte-28.8P-M042116P.bin': 'DeskPorte 28.8P, M042116P, decoded.',
                 'travelcard-fast-M012315.bin': 'TravelCard FAST, M012315, decoded.'}},
    'microcom/deskporte-33.6s': {   'title': 'Microcom DeskPorte 33.6S firmware 2.3 (Rockwell)',
    'source': 'Source: a Microcom firmware update package, converted to a flat binary.',
    'files': {'microcom-deskporte-33.6S-27-1563-1-A-2.3_14-rockwell.bin': '128 KB image.'}},
    'rockwell/vdi56sp': {   'title': 'Rockwell VDI56SP modem: K56flex 1.12AC and V.90 2.065 firmware',
    'source': 'Source: the FlashCom update packages `Rockwell-VDI56SP-K56FLEX.zip` and '
              '`Rockwell-VDI56SP-V90.zip`. We converted the `.S37` files to flat binaries.',
    'files': {   'V1120PWA-k56flex.bin': '"MODEM V1.12AC 02-15-1998", K56flex.',
                 '265P1715-v90.bin': 'V2.065, V.90 and K56flex.',
                 'BPFLV43-loader-at8000.bin': 'Flash loader, loaded at 0x8000.'},
    'notes': ['`docs/` has the AT command tables of the two images.']},
    'conexant/hcf-dsp-code': {   'title': 'Rockwell / Conexant HCF modem DSP code from drivers',
    'source': 'Source: the DSP code that the HCF drivers download into the modem. We extracted it from the '
              'Phoebe Pocket 56K drivers (Windows 98 and Windows 2000), Linuxant hcfpcimodem 1.21 and '
              'hcfusbmodem 1.21 (PowerPC), and the VDI56SP V.90 image.',
    'notes': [   'CTL files are for the 65C02-family controller. SPX files are for the signal processor.',
                 'The number in a file name is the offset of the image in its source file.']},
    'zyxel/u-1496e-plus-6.13': {   'title': 'ZyXEL U-1496E+, firmware 6.13',
    'source': 'Source: an EPROM pair (U24, U25), from the Osmocom retronetworking wiki, page Zyxel_U-1496EG (https://osmocom.org/projects/retronetworking/wiki/Zyxel_U-1496EG). The SHA-256 sums agree with the wiki attachments.',
    'files': {   'zyxel_u24_v6.13.bin': 'U24, 128 KB.',
                 'zyxel_u25_v6.13.bin': 'U25, 128 KB.',
                 'u1496e-6.13.bin': 'U24 and U25 decoded into one 68000 image.'}},
    'zyxel/u-1496e-6.15-and-s-plus-5.06b': {   'title': 'ZyXEL U-1496E 6.15 M and U-1496 S+ 5.06 beta',
    'source': 'Source: the Internet Archive items `zyxel_rom_u1496e` (U-1496E 6.15 M) and `RM506BSP_ZIP` '
              '(U-1496 S+ 5.06 beta, 1993).',
    'files': {   'TMS27C010A@DIP32_u24.BIN': 'U-1496E 6.15, U24.',
                 'TMS27C010A@DIP32_u25.BIN': 'U-1496E 6.15, U25.',
                 'RM506BSP.U24': 'S+ 5.06b, U24.',
                 'RM506BSP.U25': 'S+ 5.06b, U25.',
                 'u1496e-6.15.bin': '6.15 decoded into one 68000 image.',
                 'u1496s-5.06b.bin': '5.06b decoded into one 68000 image.'},
    'notes': ['`extracted/zyx-dsp/` has the TMS320C25 programs that the 68000 loads into the two DSPs.']},
    'zyxel/ftp-zyxel-2014': {   'title': 'ZyXEL Elite 2864, 2864I, 2864L, U-336 and Omni 288S official firmware',
    'source': 'Source: a 2014 mirror of the ZyXEL FTP site, on the Internet Archive. 35 official images, as '
              'published.'},
    'zyxel/elite-2864i-v90': {   'title': 'ZyXEL Elite 2864I V.90 client (APCM) and server (DPCM) firmware, 1999',
    'source': 'Source: the Osmocom retronetworking wiki. USA and Europe builds of the client and of the '
              'server.',
    'notes': [   '`extracted/` has the DSP programs that we cut from `eida201d` and from the Elite 2864 1.21 '
                 'image.']},
    'zyxel/elite-2864-1995': {   'title': 'ZyXEL Elite 2864 firmware 0.03 to 1.10 and 2864I 2.00',
    'source': 'Source: discmaster (archived BBS and CD-ROM files). The zip files are as published, with '
              'release notes.'},
    'zyxel/elite-2864i-1.11-europe': {   'title': 'ZyXEL Elite 2864I firmware 1.11, Europe (10/1995)',
    'source': 'Source: the Internet Archive item `zyxel-elite-2864i-firmware-v111-europe` (a floppy image '
              'with an LHarc archive).',
    'files': {   'e2864ie.111': 'Raw 68000-family image, 795 KB, loaded with `ATUPX`.',
                 'e2864i.rln': 'Release note.',
                 '2864i.mnu': 'Manual.'},
    'notes': ['`extracted/` has the DSP programs that the 68000 loads.']},
    'elsa/microlink-isdn-tl-v34': {   'files': {   'elsa_ml_isdn_tl_v34.bin': '256 KB. It has the MicroLink ISDN boot monitor, (c) 1992-98 '
                                            'ELSA AG.'},
    'source': 'Source: the Osmocom retronetworking wiki, page ELSA_Microlink_ISDNTL_V34 '
              '(https://osmocom.org/projects/retronetworking/wiki/ELSA_Microlink_ISDNTL_V34).',
    'title': 'ELSA MicroLink ISDN/TL V.34, firmware ROM'},
    'elsa/microlink-336-pcqv-1.23': {   'files': {'elsa_ml_336_pcqv_v1_23.bin': '128 KB.'},
    'hardware': ['Rockwell data pump. The ROM has Rockwell and ELSA copyright text.'],
    'source': 'Source: the Osmocom retronetworking wiki, page ELSA_Microlink_ISDNTL_V34 '
              '(https://osmocom.org/projects/retronetworking/wiki/ELSA_Microlink_ISDNTL_V34).',
    'title': 'ELSA MicroLink 33.6 PCQV, firmware 1.23'},
    'elsa/microlink-56k-basic-1.04': {   'files': {   '56kbasfw-v1.04.zip': 'As published: the firmware `Mlinet.upx`, `flash.bin`, German release '
                                       'notes (`Liesmich.txt`) and `FILE_ID.DIZ`.'},
    'source': 'Source: the Osmocom retronetworking wiki, page ELSA_MicroLink_56k_basic '
              '(https://osmocom.org/projects/retronetworking/wiki/ELSA_MicroLink_56k_basic).',
    'title': 'ELSA MicroLink 56k basic, firmware 1.04 (06/1999)'},
    'motorola/uds-v3242i': {   'files': {   'motorola_uds_v3242i_376601_1_AT27C512R.bin': 'Part 376601-1, AT27C512R, 64 KB.',
                 'motorola_uds_v3242i_376611_1_AM27C010.bin': 'Part 376611-1, AM27C010, 128 KB.'},
    'source': 'Source: the Osmocom retronetworking wiki, page Motorola_V3242i '
              '(https://osmocom.org/projects/retronetworking/wiki/Motorola_V3242i).',
    'title': 'Motorola UDS V.3242i, EPROM reads'},
    'zyxel/omni-56k': {   'files': {   'o56k_V1.10_Standard.zip': 'Firmware 1.10 (12/2001) and its release note.',
                 'o56k_V2.02_Standard.zip': 'Firmware 2.02 (12/2002) and its release note.'},
    'source': 'Source: the Osmocom retronetworking wiki, page Zyxel_Omni_56k '
              '(https://osmocom.org/projects/retronetworking/wiki/Zyxel_Omni_56k).',
    'title': 'ZyXEL Omni 56K, firmware 1.10 and 2.02 (standard)'},
    'zyxel/omni-56k-usb': {   'files': {   'Omni_56K_2.zip': 'Reference manual and user guide (PDF).',
                 'Omni_56K_USB_1.00.zip': 'Firmware 1.00 (10/2000), flash tool and release note.',
                 'Omni_56K_USB_1.01.zip': 'Firmware 1.01 (12/2000), flash tool and release note.',
                 'Omni_56K_USB_1.02.zip': 'Firmware 1.02 (12/2001), flash tool and release note.',
                 'Omni_56K_USB_1.03.zip': 'Firmware 1.03 (04/2003) and release note.'},
    'source': 'Source: the Osmocom retronetworking wiki, page Zyxel_Omni_56k_USB '
              '(https://osmocom.org/projects/retronetworking/wiki/Zyxel_Omni_56k_USB). The manuals are from '
              'the page Zyxel_Omni_56k.',
    'title': 'ZyXEL Omni 56K USB, firmware 1.00 to 1.03'},
    'usr/usr5637-usrflash-1.2.19': {   'files': {   'USR5637_Linux_USRFlash_1.2.19.zip': 'As published (05/2010): the flash tool `mdmflash`, '
                                                      'the loader `ocmfldr.hex` and the firmware '
                                                      '`modem_ei.hex`.'},
    'hardware': ['Conexant single-chip modem with an ARM controller. The DSP code is downloaded.'],
    'source': 'Source: the Osmocom retronetworking wiki, page US_Robotics_USB_56K_Faxmodem '
              '(https://osmocom.org/projects/retronetworking/wiki/US_Robotics_USB_56K_Faxmodem).',
    'title': 'U.S. Robotics USR5637 USB V.92 modem, USRFlash 1.2.19 for Linux'},
    'philips/dng9600-12': {   'files': {   'philips_dng9600-12_DNAE_1853359_G2_B1_GI27C64.bin': 'Label DNAE 1853359 G2 B1, GI 27C64, 8 '
                                                                      'KB.'},
    'notes': [   'This is a Datex-L (circuit-switched data network) terminal, not a dial-up modem. We keep '
                 'it for reference.'],
    'source': 'Source: the Osmocom retronetworking wiki, page Philips_DNG9600-12 '
              '(https://osmocom.org/projects/retronetworking/wiki/Philips_DNG9600-12).',
    'title': 'Philips DNG9600-12 Datex-L network terminal, EPROM read'},
    'usr/courier-veverything-board-reads': {   'files': {   'australia-061-7.4.16-dsp3.0.13.bin': 'Australian board 1: supervisor 061-7.4.16 '
                                                       '(04/30/98), DSP 3.0.13.',
                 'australia-061-7.6.7-dsp3.1.2.bin': 'Australian board 2: supervisor 061-7.6.7 (12/02/98), '
                                                     'DSP 3.1.2.',
                 'courier-veverything-command-reference-494-01.pdf': '3Com Courier V.Everything Modem Command Reference, part 1.024.2129-01 (June 2000). We took it from `494-01.zip` in courier-emu.',
                 'c5x-onchip-rom-25mhz-2806.bin': 'TMS320C5x on-chip ROM of the 25 MHz board 2806, 8K words. '
                                                  'The first 2K words are the same as the 20.16 MHz read in '
                                                  '`usr/courier-veverything-c51-mask-rom`.',
                 'us-20mhz-7.1.4-dsp2.2.1.bin': '20.16 MHz board, US/Canada, supervisor 7.1.4 (02/25/97), '
                                                'DSP 2.2.1. No x2.',
                 'us-20mhz-7.3.14-dsp3.0.13.bin': '20.16 MHz board, US/Canada, supervisor 7.3.14 (03/13/98), '
                                                  'DSP 3.0.13. Read before the board was flashed again.',
                 'us-20mhz-id-sdl-4.03d-7.4.16-dsp3.1.2.bin': 'The same 20.16 MHz board after it was flashed '
                                                              'with ID_SDL 4.03d: supervisor 7.4.16, DSP '
                                                              '3.1.2.',
                 'us-25mhz-2806-7.3.14-dsp3.0.13.bin': '25 MHz board 2806, US/Canada, supervisor 7.3.14, DSP '
                                                       '3.0.13.'},
    'hardware': [   'Controller: 80C186 family. Flash: 512 KB at physical 0x80000 to 0xFFFFF.',
                    'DSP: TMS320C5x (USR custom).'],
    'source': 'Sydney read the flash over the serial port of each board with the courier-emu read tools. '
              'Each 256-byte page was read two times and the two copies agree. The files come from `dumps/` '
              'in the [courier-emu](https://github.com/D-Modem/courier-emu) repository, where '
              '`manifest.json` in each folder keeps the full record.',
    'title': 'U.S. Robotics Courier V.Everything, CPU flash reads of five boards and a C5x on-chip ROM read'},
    'usr/courier-3453-reads': {   'files': {   '3453b-bootmodem.bin': '3453B/C board: boot-modem area, 272 KB.',
                 '3453b-firmware-2.2.09.bin': '3453B/C board: main firmware, supervisor 2.2.09, DSP 2.0.34, '
                                              '736 KB.',
                 '3453c-bootmodem.bin': '3453C board: boot-modem area, 272 KB.',
                 '3453c-dsp-mask-rom-0000-0fff.bin': '3453C DSP mask ROM, program 0x0000 to 0x0FFF (4K '
                                                     'words, little-endian). It is different from the ROM of '
                                                     'the older Courier.',
                 '3453c-firmware.bin': '3453C board: main firmware, 736 KB. It is the same as a published '
                                       'XMF image.'},
    'source': 'Sydney read the flash of two boards over the serial port with the XMODEM read option of the '
              'modem menu. Every block passed the CRC16 check. The DSP mask ROM was read through a DSP '
              'monitor; two reads agree. The files come from `dumps/` in the '
              '[courier-emu](https://github.com/D-Modem/courier-emu) repository.',
    'title': 'U.S. Robotics Courier 56K (3453B and 3453C), firmware, boot-modem and DSP mask ROM reads'},
    'usr/courier-3453b-2.1-2.2': {   'files': {   '3453Bv2.1.1.zip': 'Firmware 2.1.1 (XMF image and `Firmware.txt`).',
                 '3453Bv2.2.05.zip': 'Firmware 2.2.05 (XMF image and `Firmware.txt`).'},
    'source': 'Source: the USR3453B firmware downloads, as published. The files come from `docs/` in the '
              '[courier-emu](https://github.com/D-Modem/courier-emu) repository.',
    'title': 'U.S. Robotics Courier 56K (3453B), firmware 2.1.1 and 2.2.05'},
    'usr/courier-3453b-dsp-mask-rom': {   'title': 'U.S. Robotics Courier 56K (3453B, 25.8048 MHz board), DSP mask ROM',
    'source': 'Source: the on-chip ROM of the DSP of a 3453B board, read by us from a working modem '
              '(supervisor and DSP 2.1.1). The read used the DTE serial port only. The supervisor commands '
              'ATGO and ATGI loaded a reader of 32 words into the DSP program RAM. The reader read each word of '
              'program 0x0000 to 0x1FFF with TBLR while MP/MC was 0. We read all 8192 words two times, and '
              'the two reads agree. After the read, the original DSP words were put back. Nothing was written '
              'to the flash.',
    'hardware': [   'Controller: 80C186EB, 25.8048 MHz.',
                    'DSP: TMS320C5x (C51 class), 8K words of mask ROM at program 0x0000.',
                    'DAA: Si3034.'],
    'notes': [   'Each call target below 0x8000 in firmware 2.1.1 (`usr/courier-3453b-2.1-2.2`) is the start '
                 'of an instruction in this ROM.',
                 'It is different from the ROM of the 3453C (`usr/courier-3453-reads`) and from the ROM of the '
                 '20.16 MHz Courier V.Everything (`usr/courier-veverything-c51-mask-rom`).'],
    'files': {   '3453b-dsp-mask-rom-0000-1fff.bin': '3453B DSP mask ROM, program 0x0000 to 0x1FFF (8K words, '
                                                     'little-endian).'}},
    'usr/legacy-usrobotics-collection': {   'notes': [   'The `ID20*` and `ID25*` packages are Courier V.Everything ID_SDL 4.01 to 4.03 for the '
                 '20.16 MHz and 25 MHz boards.',
                 'Some packages are not from USR (for example `AFL-USR2.ZIP`, `AK3_00.RAR` and '
                 '`ACID2000.ZIP`). They are third-party patches or tools. We did not examine all of them.',
                 'We left out the caller ID programs (`AON*`) and `IDSDL302.ROM`. '
                 '`usr/courier-veverything-idsdl-3.02` has that ROM.'],
    'source': 'Source: a collection of USR update files from BBS and CD-ROM archives. The files come from '
              '`firmware/legacy-usrobotics/` in the [courier-emu](https://github.com/D-Modem/courier-emu) '
              'repository. The archives are as published.',
    'title': 'U.S. Robotics update collection: ID_SDL 4.01 to 4.03, Sportster and V.90 SDL packages, and '
             'related files'},
    'usr/usrdl-packages': {   'source': 'Source: USR support download packages, as published. The files come from `docs/usrdl/` in the '
              '[courier-emu](https://github.com/D-Modem/courier-emu) repository.',
    'title': 'U.S. Robotics flash update packages (SDL and V.92 upgrade programs)'},
    'usr/courier-i-modem': {   'hardware': ['Controller: Intel 386EX with VRTX/86.'],
    'notes': ['Each archive has `.NAC`, `.XMP` and `.SDL` update forms.'],
    'source': 'Source: USR download packages, as published. The files come from `docs/x2/` in the '
              '[courier-emu](https://github.com/D-Modem/courier-emu) repository.',
    'title': 'U.S. Robotics Courier I-modem (ISDN) firmware updates, 1.5 to 2.7'},
    'usr/total-control-nac': {   'notes': [   'NAC means Network Application Card, a card in the Total Control chassis.',
                 '`Qf060003.zip` and `Qr060103.zip` are Quad x2 modem cards: an 80186 controller and a '
                 'TMS320C50 DSP for each channel.',
                 'The `LE`, `LF`, `DP` and `LI` card images are 386-class code on VRTX32.',
                 'We left out the PC management programs (Total Control Manager, HARM, NETServer Manager and '
                 '`3Com Software.zip`).'],
    'source': 'Source: USR and 3Com download packages, as published. The files come from `docs/x2/` in the '
              '[courier-emu](https://github.com/D-Modem/courier-emu) repository. We changed spaces in file '
              'names to underscores.',
    'title': 'U.S. Robotics / 3Com Total Control and NETServer card firmware'},
}
