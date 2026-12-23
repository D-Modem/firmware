# U.S. Robotics / 3Com Total Control and NETServer card firmware

Source: USR and 3Com download packages, as published. The files come from `docs/x2/` in the [courier-emu](https://github.com/D-Modem/courier-emu) repository. We changed spaces in file names to underscores.

## Files

- `packages/`: the original update files from the maker, as they were published
- `docs/`: release notes and other text from the maker

| File | Size | Content |
|---|---|---|
| `docs/x2shoot4.pdf` | 134952 |  |
| `packages/Ct040302.zip` | 199425 |  |
| `packages/Dp030103.zip` | 390693 |  |
| `packages/HiPer_ARC_Access_Router_Card_v5_3_2.zip` | 3850727 |  |
| `packages/HiPer_DSP_E1_PRI_v3_5_13.zip` | 1279591 |  |
| `packages/HiPer_DSP_v3_5_12.zip` | 1270724 |  |
| `packages/HiPer_NMCv8_6_3.zip` | 859585 |  |
| `packages/MutliSpan_DSP_T1_PRI_v3_5_12.zip` | 1546963 |  |
| `packages/NMC333v8_7_3.zip` | 859606 |  |
| `packages/Qf060003.zip` | 371232 |  |
| `packages/Qr060103.zip` | 354027 |  |
| `packages/dp030105.zip` | 655965 |  |
| `packages/hd020005.zip` | 839445 |  |
| `packages/hd020051.zip` | 1169477 |  |
| `packages/hd35103.zip` | 1267488 |  |
| `packages/hd35105.zip` | 1269359 |  |
| `packages/he020051.zip` | 1176014 |  |
| `packages/hh080703.dmf` | 2520002 |  |
| `packages/hm060109.zip` | 880645 |  |
| `packages/hm060209.zip` | 847150 |  |
| `packages/hr020051.zip` | 1128335 |  |
| `packages/le030011.zip` | 665263 |  |
| `packages/le030022.zip` | 787063 |  |
| `packages/le030107.zip` | 807310 |  |
| `packages/le230011.zip` | 665468 |  |
| `packages/le230015.zip` | 665939 |  |
| `packages/led30206.zip` | 548866 |  |
| `packages/led30303.zip` | 607980 |  |
| `packages/lew30206.zip` | 690905 |  |
| `packages/lew30303.zip` | 750019 |  |
| `packages/lf030015.zip` | 684755 |  |
| `packages/li030534.zip` | 710659 |  |
| `packages/li030772.zip` | 681370 |  |
| `packages/li030895.zip` | 720948 |  |
| `packages/ne040172-7.dmf` | 2728828 |  |
| `packages/ne041727.zip` | 2353506 |  |
| `packages/ne050303.zip` | 3870614 |  |
| `packages/ne0503107.zip` | 3865908 |  |

The SHA-256 of each file is in [SHA256SUMS](SHA256SUMS).

## Notes

- NAC means Network Application Card, a card in the Total Control chassis.
- `Qf060003.zip` and `Qr060103.zip` are Quad x2 modem cards: an 80186 controller and a TMS320C50 DSP for each channel.
- The `LE`, `LF`, `DP` and `LI` card images are 386-class code on VRTX32.
- We left out the PC management programs (Total Control Manager, HARM, NETServer Manager and `3Com Software.zip`).

## Rights

Refer to [NOTICE.md](../../NOTICE.md).
