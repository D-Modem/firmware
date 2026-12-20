# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 D-Modem Authors
"""Metadata for each modem folder. tools/readme.py makes the README.md files from this table."""

MODELS = {
    "hayes/ultra-14400-1.3": {
        "title": "Hayes V-series ULTRA Smartmodem 14400 (2001US), firmware 1.3",
        "read": "Sydney read the chips on 2026-12-04 with an XGecu programmer (Xgpro). Each chip was read more than one time and the reads agree.",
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
        "read": "Sydney read the chips on 2026-11-23 with an XGecu programmer (Xgpro). Each chip was read more than one time and the reads agree.",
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
        "read": "Sydney read the chip on 2026-11-19 with an XGecu programmer (Xgpro). The chip was read more than one time and the reads agree.",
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
        "read": "Sydney read the chips on 2026-12-05. The chips are Mitsubishi M5L27256K. The ID check was off, because the chips gave ID 0x0304.",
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
        "read": "Sydney removed U32 from the board and read it on an XGecu T48 on 2026-12-02. The chip was read more than one time and the reads agree.",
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
        "read": "Sydney read the chips on 2026-11-19 with an XGecu programmer (Xgpro), as 27C020. Each chip was read more than one time and the reads agree.",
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
        "read": "Sydney read the chips on an XGecu T48 as AM27C020 (ID 0x01 0x97). The byte sum of each chip agrees with the checksum on its label.",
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
    "zyxel/u-1496e-plus-6.13": {
        "title": "ZyXEL U-1496E+, firmware 6.13",
        "read": "Sydney read the two EPROMs, U24 and U25, labels \"U-1496E+ V6.13\".",
        "hardware": [
            "CPU: Motorola MC68HC000P16.",
            "Two TMS320C25 DSPs. The CPU loads their programs into RAM.",
            "ZyXEL gate arrays ZX1001 and ZX1002.",
        ],
        "files": {
            "zyxel_u24_v6.13.bin": "U24, 128 KB.",
            "zyxel_u25_v6.13.bin": "U25, 128 KB.",
        },
        "notes": [
            "The data in the chips is encoded. It is the same encoding as the 5.06 beta images on the Internet Archive.",
        ],
    },
    "zoom/56k-lt-voice-s052099g": {
        "title": "Zoom External 56K LT Voice Faxmodem (\"56K Dualmode\"), Lucent build s052099g",
        "read": "Sydney supplied the file in 2026-11. The file name says EEPROM, but the file is the 256 KB program flash.",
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
}
