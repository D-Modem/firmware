# Rockwell / Conexant HCF modem DSP code from drivers

Source: the DSP code that the HCF drivers download into the modem. We extracted it from the Phoebe Pocket 56K drivers (Windows 98 and Windows 2000), Linuxant hcfpcimodem 1.21 and hcfusbmodem 1.21 (PowerPC), and the VDI56SP V.90 image.

## Files

- `extracted/`: parts that we cut or decoded from the images (for example DSP programs)

| File | Size | Content |
|---|---|---|
| `extracted/00_CTL_007090.dram` | 2439 |  |
| `extracted/00_CTL_01c800.dram` | 31145 |  |
| `extracted/00_CTL_07504c.dram` | 67651 |  |
| `extracted/00_CTL_09cc20.dram` | 31570 |  |
| `extracted/01_CTL_007a20.dram` | 7481 |  |
| `extracted/01_CTL_0241b0.dram` | 22107 |  |
| `extracted/01_CTL_0a4780.dram` | 33749 |  |
| `extracted/01_SPX_085ae0.dram` | 61531 |  |
| `extracted/02_CTL_029810.dram` | 18096 |  |
| `extracted/02_CTL_0acb60.dram` | 67651 |  |
| `extracted/03_CTL_017d10.dram` | 6196 |  |
| `extracted/03_CTL_02dec4.dram` | 14822 |  |
| `extracted/03_SPX_0bd5c0.dram` | 21514 |  |
| `extracted/04_CTL_0318b0.dram` | 19894 |  |
| `extracted/04_SPX_01c960.dram` | 13694 |  |
| `extracted/04_SPX_0c29e0.dram` | 19407 |  |
| `extracted/05_CTL_03666c.dram` | 19976 |  |
| `extracted/05_SPX_0c75c0.dram` | 61531 |  |
| `extracted/06_SPX_03c4d4.dram` | 21554 |  |
| `extracted/07_SPX_04190c.dram` | 27285 |  |
| `extracted/08_SPX_0483a8.dram` | 11566 |  |
| `extracted/09_SPX_04b0dc.dram` | 17565 |  |
| `extracted/10_SPX_04f580.dram` | 23812 |  |
| `extracted/11_SPX_055288.dram` | 6847 |  |
| `extracted/CTLFLEX_DATA.dram` | 14821 |  |
| `extracted/CTLV34F_DATA.dram` | 19975 |  |
| `extracted/CTL_DATA.dram` | 19893 |  |
| `extracted/CTL_DATA_L8371DP.dram` | 31144 |  |
| `extracted/CTL_DATA_L8373DP.dram` | 22199 |  |
| `extracted/CTL_DATA_L8374DP.dram` | 18246 |  |
| `extracted/SPXFLEX_DATA.dram` | 17564 |  |
| `extracted/SPXV34F_DATA.dram` | 6846 |  |
| `extracted/SPX_DATA.dram` | 23811 |  |
| `extracted/SPX_DATA_L8371DP.dram` | 21553 |  |
| `extracted/SPX_DATA_L8373DP.dram` | 27284 |  |
| `extracted/SPX_DATA_L8374DP.dram` | 11565 |  |

The SHA-256 of each file is in [SHA256SUMS](SHA256SUMS).

## Notes

- CTL files are for the 65C02-family controller. SPX files are for the signal processor.
- The number in a file name is the offset of the image in its source file.

## Rights

Refer to [NOTICE.md](../../NOTICE.md).
