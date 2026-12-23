============================================================
                  CM VERSION MANAGER v1.1
                     Madden NFL 08 PC
============================================================

Developer : kalCM
Project   : Classic Madden 08 (CM08)
Platform  : Windows
Version   : 1.1


------------------------------------------------------------
1. OVERVIEW
------------------------------------------------------------

CM Version Manager is a utility for decoding and creating
custom ver.dat files used by Madden NFL 08 PC to display
version text on the game's main menu.

The utility supports original and modified Madden databases
without requiring changes to the game executable or database.


------------------------------------------------------------
2. INSTALLATION
------------------------------------------------------------

1. Extract the entire ZIP archive to a folder of your choice.
2. Double-click "CM Version Manager.exe".

The standalone Windows release includes its required Python
runtime and dependencies. No separate installation of Python
or CustomTkinter is required.

IMPORTANT:
Do not remove or relocate the "_internal" folder. It must
remain alongside the executable for the application to work.


------------------------------------------------------------
3. HOW TO USE
------------------------------------------------------------

1. Browse to the DB_TEMPLATES.dat file currently used by
   your game (most likely, Documents/Madden NFL 08 if using a modded DB_TEMPLATES.dat).

2. Optionally open its matching ver.dat file to decode
   the existing version text.

3. Enter the exact text you want displayed on the game's
   main menu.

   Examples:
       CM v1.0
       Classic Madden 08
       My Custom Mod v2.0

4. Click "Export ver.dat" and save the file to an empty
   staging folder.

5. Back up any existing ver.dat file located in:

       Documents\Madden NFL 08\

6. Copy the newly exported ver.dat into that directory.

7. Restart Madden NFL 08.

IMPORTANT:
Whenever DB_TEMPLATES.dat changes, you must re-export
ver.dat using the updated database.


------------------------------------------------------------
4. FEATURES
------------------------------------------------------------

  - Encode and decode Madden NFL 08 version files.
  - Automatic database-specific XOR key calculation.
  - Copy XOR key to clipboard.
  - Support for original and modified databases.
  - Optional override for non-standard database filenames.
  - Automatic input validation.
  - Protection against overwriting existing files.


------------------------------------------------------------
5. LIMITATIONS
------------------------------------------------------------

  - Version text must contain 1-31 printable ASCII
    characters.

  - Unicode and non-ASCII characters are not supported.

  - The 31-character limit is based on observed in-game
    display behavior. There's a probably a way to increase
    but 31 characters should be plenty. 

  - Long version labels may be visually constrained by
    the game's interface.

  - The selected DB_TEMPLATES.dat must match the database
    actively used by Madden NFL 08.

  - An incorrect database may produce invalid text or
    cause the game to display its fallback version (v0.0).

  - Database filename validation does not verify the
    internal structure of the selected file.


------------------------------------------------------------
6. TECHNICAL DETAILS
------------------------------------------------------------

Through reverse engineering of the Madden NFL 08 executable,
the version file encoding mechanism was identified.

The game derives a four-byte XOR key from the contents of
DB_TEMPLATES.dat using CRC32.

Algorithm:

    	CRC32 Seed    : 0xFFFFFFFF
	Key Length    : 4 bytes
	Byte Order    : Big-endian
	Encoding      : Repeating XOR
	Decoding      : Repeating XOR
	Character Set : Printable ASCII
	Maximum Length: 31 bytes

Python CRC32 implementation:
	zlib.crc32(database_bytes, 0xffffffff)

Encoding and decoding use the same symmetric XOR operation.
Version text is encoded exactly as entered by the user.


------------------------------------------------------------
7. FILE SAFETY
------------------------------------------------------------

CM Version Manager does not modify:

	The Madden NFL 08 executable.

	DB_TEMPLATES.dat.

	Roster or franchise files.

	Stadium, uniform or other game assets.

Existing files are never overwritten by the utility.

Exported ver.dat files must be manually installed by the
user.

Always back up your original files before making changes.

------------------------------------------------------------
8. SOURCE CODE
------------------------------------------------------------

A separate source-code distribution is available for
developers and modders interested in the implementation.

The source version requires Python and CustomTkinter.

The standalone Windows release includes its required
runtime dependencies.


CM Version Manager is an unofficial, community-developed
modding utility. Feel free to edit it and do as you wish.
This belongs to the Madden NFL 08 community.

Development and reverse engineering:
kalCM
