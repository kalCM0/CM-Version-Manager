# CM Version Manager

**Madden NFL 08 PC | Windows | v1.1**

Part of the **Classic Madden 08 (CM08)** project.

CM Version Manager is a standalone utility for decoding and creating custom `ver.dat` files, allowing users and mod developers to customize the version text displayed on the Madden NFL 08 main menu.

No game executable or database modifications are required.

## Screenshots

### CM Version Manager v1.1

![CM Version Manager interface](screenshots/manager.png)

### Custom In-Game Version Text

![Madden NFL 08 custom version text](screenshots/madden.jpg)


## Downloads

[Download CM Version Manager — Latest Release](../../releases/latest)

The standalone Windows release includes all required runtime dependencies. No separate Python installation is required.

Source code is also available under the MIT License.

## Features

- Encode and decode Madden NFL 08 version files.
- Automatically calculate database-specific XOR keys.
- Copy XOR keys to the clipboard.
- Support original and modified databases.
- Optional support for non-standard database filenames.
- Live character counter and input validation.
- Right-click editing menu.
- Session-based file-dialog directory memory.
- Protection against overwriting existing files.
- Modern dark graphical interface.
- Standalone Windows executable.

## Installation

1. Download the standalone Windows release.
2. Extract the entire ZIP archive.
3. Launch `CM Version Manager.exe`.

**Important:** The `_internal` folder must remain alongside the executable.

## Usage

1. Browse to the active `DB_TEMPLATES.dat` used by your game.
2. Optionally open its matching `ver.dat` to decode the existing version text.
3. Enter your desired version text.
4. Export `ver.dat` into an empty staging folder.
5. Back up any existing `ver.dat` in `Documents\Madden NFL 08`.
6. Copy the exported file into that directory.
7. Restart Madden NFL 08.

Re-export your version file whenever the active database changes.

## Technical Background

Through reverse engineering of the Madden NFL 08 executable, the version file encoding mechanism was identified.

The game derives a four-byte XOR key from the contents of `DB_TEMPLATES.dat`.

| Property | Value |
|---|---|
| Checksum | CRC32 |
| CRC32 seed | `0xFFFFFFFF` |
| Key length | 4 bytes |
| Byte order | Big-endian |
| Encoding | Repeating XOR |
| Decoding | Repeating XOR |
| Supported characters | Printable ASCII |
| Utility text limit | 31 characters |

The CRC32 calculation is implemented using Python's `zlib.crc32(database_bytes, 0xffffffff)`.

Encoding and decoding use the same symmetric XOR transformation. No automatic prefix, padding or terminator is added.

## Limitations

- Version text must contain 1–31 printable ASCII characters.
- Unicode is not supported.
- The 31-character limit is based on observed in-game display behavior.
- The selected database must match the database actively used by the game.
- Database filename validation does not verify internal database structure.
- File-dialog directory memory is limited to the current session.

## Running From Source

The original development environment uses Python 3.14.10 (64-bit).

Install the dependencies:

`python -m pip install -r requirements.txt`

Launch the application:

`python manager.py`

## Building From Source

The standalone Windows executable is built using PyInstaller.

See [BUILD.txt](BUILD.txt) for complete build instructions.

## Documentation

- [User Guide](README.txt)
- [Version History](CHANGELOG.txt)
- [Build Instructions](BUILD.txt)
- [MIT License](LICENSE.txt)

## File Safety

CM Version Manager does not modify the game executable, database, rosters, franchise files or other game assets.

Existing files are never overwritten by the utility.

Always back up your original files before installing exported version files.

## License

CM Version Manager is released under the MIT License.

Third-party dependencies remain subject to their respective licenses.

## Credits

**Development and reverse engineering:** kalCM

**Project:** Classic Madden 08 (CM08)

Developed for the Madden NFL 08 PC modding community.

---

*CM Version Manager is an unofficial modding utility and is not affiliated with or endorsed by Electronic Arts, EA Sports or the NFL.*
