# How the collection works

## 1. Layout

Each modem has one folder, `<maker>/<model>-<firmware version>/`. The folder has these items:

| Item | Content |
|---|---|
| `README.md` | The modem, the chips, how we read the chips, and the content of each file. |
| `rom/` | The firmware images. For a chip read, keep the raw read as the programmer saved it, and add derived files (byte-swapped, interleaved or cut) next to it. For an update file, put the flat image here. |
| `packages/` | The original update files from the maker, as they were published. |
| `extracted/` | Parts that we cut or decoded from the images, for example DSP programs. |
| `docs/` | Release notes and other text from the maker. |
| `photos/` | Photos of the modem, the labels and the board. The long edge is at most 2000 pixels. The photos have no EXIF data. |
| `SHA256SUMS` | The SHA-256 of each file in the subfolders. |

## 2. What we keep

- Add chip reads and the firmware from public update files.
- Write the source of each file in the README of the folder. If you do not know the source, write that.
- Do not add the contents of a settings EEPROM or a RAM dump. These can contain phone numbers, a serial number or other personal data.
- Do not add operating system files, drivers or disk images that only carry a firmware file. Add the firmware file.

## 3. Verify the files

Do this procedure in the root of the repository:

```sh
python3 tools/verify.py
```

The script runs `sha256sum`-type checks on each folder. It also finds files that are not in `SHA256SUMS`. To examine only some folders, give their paths:

```sh
python3 tools/verify.py telebit/t3000-la3.00
```

The CI workflow does the check on each pull request for the folders that the pull request changes. A push to `main` checks all folders.

## 4. Add a dump

1. Read each chip two or more times. Make sure that the reads are the same.
2. Make the folder `<maker>/<model>-<firmware version>/` and put the files in the subfolders.
3. Remove the EXIF data from the photos and make the long edge 2000 pixels or less. Put the photos in `photos/`.
4. Add an entry for the folder to `tools/models.py`.
5. Run `python3 tools/readme.py`. The script writes `README.md` and `SHA256SUMS` for each folder, and the table in the top `README.md`.
6. Run `python3 tools/verify.py`.

## 5. Copies in other archives

We also send each chip read to the Internet Archive. The README of each modem gives the link to its copy when the copy is available. The firmware from public update files is already in public archives.
