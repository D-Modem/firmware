# U.S. Robotics Courier 56K (3453B, 25.8048 MHz board), DSP mask ROM

Source: the on-chip ROM of the DSP of a 3453B board, read by us from a working modem (supervisor and DSP 2.1.1). The read used the DTE serial port only. The supervisor commands ATGO and ATGI loaded a reader of 32 words into the DSP program RAM. The reader read each word of program 0x0000 to 0x1FFF with TBLR while MP/MC was 0. We read all 8192 words two times, and the two reads agree. After the read, the original DSP words were put back. Nothing was written to the flash.

## Hardware

- Controller: 80C186EB, 25.8048 MHz.
- DSP: TMS320C5x (C51 class), 8K words of mask ROM at program 0x0000.
- DAA: Si3034.

## Files

- `rom/`: firmware images: chip reads, or the flat image from an update file

| File | Size | Content |
|---|---|---|
| `rom/3453b-dsp-mask-rom-0000-1fff.bin` | 16384 | 3453B DSP mask ROM, program 0x0000 to 0x1FFF (8K words, little-endian). |

The SHA-256 of each file is in [SHA256SUMS](SHA256SUMS).

## Notes

- Each call target below 0x8000 in firmware 2.1.1 (`usr/courier-3453b-2.1-2.2`) is the start of an instruction in this ROM.
- It is different from the ROM of the 3453C (`usr/courier-3453-reads`) and from the ROM of the 20.16 MHz Courier V.Everything (`usr/courier-veverything-c51-mask-rom`).

## Rights

Refer to [NOTICE.md](../../NOTICE.md).
