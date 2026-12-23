# U.S. Robotics Courier 56K (3453B and 3453C), firmware, boot-modem and DSP mask ROM reads

Sydney read the flash of two boards over the serial port with the XMODEM read option of the modem menu. Every block passed the CRC16 check. The DSP mask ROM was read through a DSP monitor; two reads agree. The files come from `dumps/` in the [courier-emu](https://github.com/D-Modem/courier-emu) repository.

## Files

- `rom/`: firmware images: chip reads, or the flat image from an update file

| File | Size | Content |
|---|---|---|
| `rom/3453b-bootmodem.bin` | 278528 | 3453B/C board: boot-modem area, 272 KB. |
| `rom/3453b-firmware-2.2.09.bin` | 753664 | 3453B/C board: main firmware, supervisor 2.2.09, DSP 2.0.34, 736 KB. |
| `rom/3453c-bootmodem.bin` | 278528 | 3453C board: boot-modem area, 272 KB. |
| `rom/3453c-dsp-mask-rom-0000-0fff.bin` | 8192 | 3453C DSP mask ROM, program 0x0000 to 0x0FFF (4K words, little-endian). It is different from the ROM of the older Courier. |
| `rom/3453c-firmware.bin` | 753664 | 3453C board: main firmware, 736 KB. It is the same as a published XMF image. |

The SHA-256 of each file is in [SHA256SUMS](SHA256SUMS).

## Rights

Refer to [NOTICE.md](../../NOTICE.md).
