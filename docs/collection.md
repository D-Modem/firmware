# How the collection works

## 1. Layout

Each modem has one folder, `<maker>/<model>-<firmware version>/`. The folder has these items:

| Item | Content |
|---|---|
| `README.md` | The modem, the chips, how we read the chips, and the content of each file. |
| `rom/` | The chip reads. Keep the raw read as the programmer saved it. Add derived files (byte-swapped, interleaved or cut) next to the raw read. |
| `photos/` | Photos of the modem, the labels and the board. The long edge is at most 2000 pixels. The photos have no EXIF data. |
| `SHA256SUMS` | The SHA-256 of each file in `rom/` and `photos/`. |

## 2. What we keep

- Keep only firmware that you read from a chip, or that you got from a modem that you have.
- Do not add an image that is already available from the Internet Archive or a vendor site. Give a link to it in the README of the modem.
- Do not add the contents of a settings EEPROM or a RAM dump. These can contain phone numbers, a serial number or other personal data.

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
2. Make the folder `<maker>/<model>-<firmware version>/` and put the reads in `rom/`.
3. Remove the EXIF data from the photos and make the long edge 2000 pixels or less. Put the photos in `photos/`.
4. Add an entry for the folder to `tools/models.py`.
5. Run `python3 tools/readme.py`. The script writes `README.md` and `SHA256SUMS` for each folder.
6. Run `python3 tools/verify.py`.
7. Add the modem to the table in the top `README.md`.

## 5. Copies in other archives

We also send each dump to the Internet Archive. The README of each modem gives the link to its copy when the copy is available.
