# ZyXEL Elite 2864I V.90 client (APCM) and server (DPCM) firmware, 1999

Source: the Osmocom retronetworking wiki. USA and Europe builds of the client and of the server.

## Files

- `packages/`: the original update files from the maker, as they were published
- `extracted/`: parts that we cut or decoded from the images (for example DSP programs)

| File | Size | Content |
|---|---|---|
| `extracted/e2864-121-prog-g-region.bin` | 28672 |  |
| `extracted/eida201d-ram-dspa_main.bin` | 15514 |  |
| `extracted/eida201d-ram-dspb_main.bin` | 8008 |  |
| `extracted/eida201d-ram-isdna.bin` | 20134 |  |
| `extracted/eida201d-ram-isdnb.bin` | 20140 |  |
| `extracted/eida201d-ram-prog-c.bin` | 7300 |  |
| `extracted/eida201d-ram-prog-d.bin` | 1662 |  |
| `extracted/prog-e.bin` | 24402 |  |
| `extracted/prog-f.bin` | 28552 |  |
| `extracted/prog-g.bin` | 14560 |  |
| `extracted/v90-client-h.bin` | 12810 |  |
| `extracted/v90-client-i.bin` | 12278 |  |
| `extracted/v90-server.bin` | 19456 |  |
| `packages/eiaa200n.zip` | 551022 |  |
| `packages/eiae200n.zip` | 551364 |  |
| `packages/eida201d.zip` | 546733 |  |
| `packages/eide201d.zip` | 547037 |  |

The SHA-256 of each file is in [SHA256SUMS](SHA256SUMS).

## Notes

- `extracted/` has the DSP programs that we cut from `eida201d` and from the Elite 2864 1.21 image.

## Rights

Refer to [NOTICE.md](../../NOTICE.md).
