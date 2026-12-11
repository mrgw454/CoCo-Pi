# FUZIX for CoCo 2 and CoCo 3

FUZIX provides a Unix-style shell on an emulated CoCo 3, with files and folders,
command-line tools, DECB disk-image utilities, BASIC compatibility and text games.
Both profiles use an MC6809, 512 KB RAM, normal machine speed and an RGB
80-column light-on-black console.

## CoCo 2 MOOH 42-column profile

Under **CoCo2 (XRoar)**, choose **TRS-80 Color Computer 2 FUZIX MOOH 42-col
(SD + DriveWire, 6809, 512KB)**. It uses a separate SD image and dedicated
pyDriveWire server. The first launch prepares writable media under
EMU/FUZIX/FCC-<version>/mooh-42; existing CoCo 3 and personal disks stay separate.

This profile needs the 8 KB CoCo 2 bas13.rom and extbas11.rom files, plus a
**64 KB SDBOOT eprom8.rom** in the shared roms folder. SDBOOT is separate from
the stock machine ROM collection. Use the eprom8.rom build from
[SDBOOT](https://gitlab.com/tormod/sdboot), whose source includes the bootrom
build target. An 8 KB sdboot.bin is not the required cartridge image.
The Launcher reports a missing prerequisite before starting the emulator.
Keep a custom ROM unchanged and provide the matching file separately.

Log in as root and run shutdown before closing the emulator. This profile has
a 42-column console; the CoCo 3 profiles below retain their 80-column console.

## Start a system

Choose **Maintenance: Update Utilities → Update CoCo-Pi Launcher and Build Scripts**, then use **Download ROMs** if needed. Run **Maintenance: Download Utilities → Prepare CoCo 3 FUZIX (IDE + DriveWire)**.
Choose **CoCo3 (XRoar)** and select:

- **Tandy Color Computer 3 FUZIX (IDE, 6809, 512KB)** for a local IDE system.
- **Tandy Color Computer 3 FUZIX (DriveWire, 6809, 512KB)** for storage and time
  supplied by a dedicated local pyDriveWire server.

The Launcher prepares separate writable copies on first use. Existing FUZIX
installations and personal disks are retained. Prepared media is under
`EMU/FUZIX/FCC-<version>/ide` or `drivewire` in the shared media folder.

Press Enter to keep the displayed date/time when prompted. Log in as `root`;
the supplied system has no root password. Run `shutdown`, wait for **Halted**,
then close the emulator. The DriveWire server started for that session closes
with the emulator; existing DriveWire services are left alone.

## Everyday commands

```sh
ls
pwd
mkdir /root/work
cd /root/work
echo Hello > hello.txt
cat hello.txt
```

Use `Ctrl+C` to interrupt a command. Keep a copy of your writable image before
experimenting with system files or replacing an installation.

## DriveWire features

The DriveWire profile boots through the Becker interface. Its dedicated server
uses a local connection and its own disk assignments; HDB-DOS disk-number
translation is disabled for FUZIX filesystems.

| DriveWire drive | Image | Guest use |
| --- | --- | --- |
| 0 | `boot.dsk` | System bootstrap |
| 1 | `root.img` | Root filesystem, already mounted as `/` |
| 2 | `data.img` | Separate writable data filesystem, `/dev/rd2` |
| 3 | Optional `extra.img` | Another assigned filesystem, `/dev/rd3` |

Display the server's date/time or set FUZIX's clock from it:

```sh
dwdate -d
dwdate -s
```

Mount the additional data filesystem:

```sh
mkdir /mnt/data
mount /dev/rd2 /mnt/data
echo Hello > /mnt/data/hello.txt
cat /mnt/data/hello.txt
umount /mnt/data
```

Create the mount folder only once. Unmount a data filesystem before replacing
its host image. Close the guest and server before editing images with DiskShed.
Use compatible standalone FUZIX filesystem images, with 512-byte filesystem
blocks and big-endian metadata. DriveWire transfers their underlying sectors
as 256-byte units; do not enable HDB-DOS slot translation.

To use another filesystem, shut down FUZIX, place a compatible image named
`extra.img` beside the DriveWire profile’s `root.img`, and restart. Mount it
with `mount /dev/rd3 /mnt/extra` after creating `/mnt/extra`.

## Outbound Telnet

Start the DriveWire terminal, then connect to a text service or BBS:

```text
dwterm
tcp connect hostname port
```

For example, use the host and port published by your BBS. The host computer
provides the network connection. The terminal supports basic ANSI colors and
cursor controls. Press **Ctrl+A**, then **q**, to return to the FUZIX shell;
**Ctrl+A**, then **?**, shows its local commands. Telnet traffic is unencrypted.

## DECB disk images and BASIC

The `decb` command works with DECB images inside FUZIX:

```sh
decb mkfs /root/basic.dsk
decb ls /root/basic.dsk
decb -a3 put /root/basic.dsk hello.txt HELLO.TXT
decb get /root/basic.dsk HELLO.TXT copy.txt
```

`detoken` converts supported tokenized BASIC files to text.

Start Color BASIC with a writable DECB image:

```sh
cbe /root/basic.dsk
```

For example:

```basic
10 PRINT "HELLO FROM FUZIX"
RUN
SAVE "HELLO"
NEW
LOAD "HELLO"
RUN
```

Press **Escape/Break** to return to the FUZIX shell. BASIC uses the FUZIX console
and the selected disk image. It is intended for compatible BASIC programs;
software that directly controls CoCo hardware needs an ordinary CoCo profile.

CBE requires owner-supplied stock Color BASIC 1.3, Extended Color BASIC 1.1 and
Disk Extended Color BASIC 1.1 ROMs. With DiskShed installed, the Launcher copies
matching `bas13.rom`, `extbas11.rom` and `disk11.rom` files from the normal ROM
folder into a new guest system. ROMs are separate from the FUZIX download.

## Games

Start **Super Star Trek** with `/usr/games/startrek` or **Adventure** with
`/usr/games/advent`. List the rest with `ls /usr/games`. Follow each game's
prompts; use its quit command when offered. Game-specific notices and source
are included with the system's corresponding source download.

## If startup fails

- Missing images: update the Launcher/build-script package and run the FUZIX
  preparation action. The current update includes the ready-to-use FUZIX system.
- Missing ROM: install the matching ROM collection. IDE needs `hdblba.rom`;
  DriveWire needs the CoCo 3 Becker ROM `hdbdw3bc3.rom`.
- A session lock remains after an interruption: first close its emulator and
  dedicated server. Remove only that system's `session.lock` folder after
  confirming both processes have exited.
- BASIC reports a missing ROM: install the three stock BASIC ROMs and DiskShed,
  then prepare a new system copy or add them with DiskShed under
  `/usr/share/roms/` as `basic.rom`, `ecb.rom`, and `disk.rom`.

## Building from source

`bash ~/source/make-FUZIX.sh --mode diskimage` builds both profiles and their
private FCC toolchain in an isolated directory. It preserves existing source
trees and installations. Use `--mode diskimage --help` for options, including
`--source-cache` for the corresponding source archive supplied with updates.
The source cache also supports pinned private Git clones.
The independent default `fixture` mode remains available for filesystem tests
for CoCo 3, CoCo 2 cartridge and Dragon/MOOH targets.
