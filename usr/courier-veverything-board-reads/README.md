# U.S. Robotics Courier V.Everything, CPU flash reads of five boards and a C5x on-chip ROM read

Sydney read the flash over the serial port of each board with the courier-emu read tools. Each 256-byte page was read two times and the two copies agree. The files come from `dumps/` in the [courier-emu](https://github.com/D-Modem/courier-emu) repository, where `manifest.json` in each folder keeps the full record.

## Hardware

- Controller: 80C186 family. Flash: 512 KB at physical 0x80000 to 0xFFFFF.
- DSP: TMS320C5x (USR custom).

## Files

- `rom/`: firmware images: chip reads, or the flat image from an update file
- `docs/`: release notes and other text from the maker

| File | Size | Content |
|---|---|---|
| `docs/courier-veverything-command-reference-494-01.pdf` | 1828744 | 3Com Courier V.Everything Modem Command Reference, part 1.024.2129-01 (June 2000). We took it from `494-01.zip` in courier-emu. |
| `rom/australia-061-7.4.16-dsp3.0.13.bin` | 524288 | Australian board 1: supervisor 061-7.4.16 (04/30/98), DSP 3.0.13. |
| `rom/australia-061-7.6.7-dsp3.1.2.bin` | 524288 | Australian board 2: supervisor 061-7.6.7 (12/02/98), DSP 3.1.2. |
| `rom/c5x-onchip-rom-25mhz-2806.bin` | 16384 | TMS320C5x on-chip ROM of the 25 MHz board 2806, 8K words. The first 2K words are the same as the 20.16 MHz read in `usr/courier-veverything-c51-mask-rom`. |
| `rom/us-20mhz-7.1.4-dsp2.2.1.bin` | 524288 | 20.16 MHz board, US/Canada, supervisor 7.1.4 (02/25/97), DSP 2.2.1. No x2. |
| `rom/us-20mhz-7.3.14-dsp3.0.13.bin` | 524288 | 20.16 MHz board, US/Canada, supervisor 7.3.14 (03/13/98), DSP 3.0.13. Read before the board was flashed again. |
| `rom/us-20mhz-id-sdl-4.03d-7.4.16-dsp3.1.2.bin` | 524288 | The same 20.16 MHz board after it was flashed with ID_SDL 4.03d: supervisor 7.4.16, DSP 3.1.2. |
| `rom/us-25mhz-2806-7.3.14-dsp3.0.13.bin` | 524288 | 25 MHz board 2806, US/Canada, supervisor 7.3.14, DSP 3.0.13. |

The SHA-256 of each file is in [SHA256SUMS](SHA256SUMS).

## Rights

Refer to [NOTICE.md](../../NOTICE.md).
