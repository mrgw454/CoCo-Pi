# DWX DriveWire Explorer

DWX runs on the CoCo and browses the folders and disk images served by your
CoCo-Pi's pyDriveWire server. The left pane shows host folders and `.DSK` files;
the right pane lists the DECB programs inside the selected disk image.

## Install or refresh DWX

Choose **Maintenance: Update Utilities → Update CoCo-Pi Launcher and Build
Scripts**, then **Apply CoCo-Pi Fixes**. The [changelog](CHANGELOG.md) lists the
current update and recovery-copy location. No SD-card reflash is needed.

To refresh only the browser disk, use **Maintenance: Download Utilities → Install or refresh DWX browser disk**.

The managed browser disks are `/media/share1/DW4/DWX/DWX.dsk` (the shipped
pyDriveWire startup disk) and `/media/share1/DW4/UTILS/DWX.DSK`. The update keeps
your server/serial settings and other guest disks. It does not change a custom
startup-disk selection. Known distribution copies in existing `RON` folders
are also refreshed; custom copies are retained.

Save work on connected CoCos before remounting disks or restarting the server.
If pyDriveWire is already running, remount the updated DWX disk or restart it
through **System Services**, then reload DWX; a program already in RAM does
not change when its disk file is updated.

## Start the browser

1. Start pyDriveWire on the Pi and mount `DWX.dsk` in Drive 0 if it is not
   already selected. Keep the server's host directory set to the collection
   you want to browse, such as `/media/share1`.
2. Start a CoCo emulator configured for DriveWire, or connect your real CoCo
   using its appropriate serial or Ethernet hardware.
3. On the CoCo, enter `RUN"DWX.BAS"` and select the matching transport:

| Choice | Transport |
| --- | --- |
| 1 | CoCo 1 bit-banger, 38,400 bps |
| 2 | CoCo 2 bit-banger, 57,600 bps |
| 3 | CoCo 3 bit-banger, 115,200 bps |
| 4 | Becker port for the CoCo-Pi emulator profiles |
| 5 | RS-232 Pak at `$FF68`, 115,200 bps |
| 6 | CoCoIO Ethernet (experimental) |
| 7 | CoCoIO diagnostic |

The CoCo's transport must match its ROM/profile and the corresponding Pi server
connection. Emulator users normally choose **4**, not the serial or CoCoIO
options. CoCoIO means a Wiznet-based interface attached to the CoCo; the Pi's
ordinary Ethernet socket is not a substitute for that hardware.

## Browse and launch

| Key | Action |
| --- | --- |
| Up / Down | Select a folder, disk, or program |
| Enter in the left pane | Open a folder or select a disk image |
| Tab / Left / Right | Switch panes |
| Enter in the right pane | Launch the selected BASIC or binary program |
| S | Toggle alphabetical sorting of the disk directory |
| Shift-T | Cycle available display modes |
| BREAK | Return to BASIC |

Host folders can have long names; files inside a DECB disk still use its 8.3
filenames. Selecting a different host disk changes the server's Drive 0 media.
Save any work using that drive first.


### CoCoIO network setup

DWX tries DHCP first. Press **S** at startup for setup, then **5** to enter an
available static IP, mask and gateway as fallback if DHCP fails. Public builds
leave the static IP unset; without a configured fallback, DHCP failure returns
to setup. Press **2** to disable DHCP and use static addressing directly.
Settings edited on this screen last until DWX is reloaded.

Both PROMless and boot-ROM-equipped CoCoIO cartridges use the same browser.
The network boot ROM does not need to run first. Option **7** runs the DHCP
diagnostic. A BIN launch can work from SDC-DOS; BASIC files still require the
separate CoCoIO-aware DOS described below.

Use one stock DWX CoCoIO client at a time: copies share a software MAC and one
pyDriveWire TCP listener serves one accepted client. After powering off/resetting
a CoCo, an old TCP session may remain. Save work on other connected machines
before restarting pyDriveWire to clear a connection that blocks a new client.

## CoCoIO and the DOS-ROM

For CoCoIO, check the server address and port on its setup screen. The usual
pyDriveWire TCP port is **65504**. Keep a known-working disk copy while trying
the experimental CoCoIO option.

**Binary programs:** DWX's CoCoIO loader can load and execute `.BIN` files
directly over Ethernet, without replacing SDC-DOS or another active DOS-ROM.

**BASIC programs and native commands:** `.BAS` loading and BASIC `DIR`/`LOAD`
over CoCoIO need a compatible CoCoIO-aware DOS-ROM, such as `hdbdw3io.rom`.
SDC-DOS and Becker HDB-DOS do not route those commands through CoCoIO. The
optional DOS-ROM and its loading helper are not included in this browser-only
SD update. Changing a ROM or flash bank is a separate operation.

## If a launch fails

Update both Launcher/build scripts and numbered fixes, then remount the new
browser disk and reload DWX. Confirm the transport and DOS-ROM match your
connection. For CoCoIO, try a known `.BIN` first and remember the separate ROM
requirement for `.BAS` files. Report the exact filename, transport, CoCo model,
active DOS-ROM and error if the problem continues.

For host-side disk inspection or file copying, use [DiskShed](https://coco-pi.net/docs/coco-pi/diskshed).

## Program loading update

The current DWX update corrects CoCo 3 program loading and filename handling.
Reload DWX after updating its disk image. Existing network settings are retained.

Programs loaded over CoCoIO still use the active DOS for their later disk
operations. If you used `DRIVE 0,#0` only to load DWX from a serial server,
load the driver with `LOADM "DWXIO.BIN"`, select the required local SD disk
with `DRIVE 0,"/path/disk.dsk"`, then use `EXEC 10336`. This starts the driver
at its current `$2860` entry and leaves native disk reads on the selected SD
image. Normal DWX loading directly from SD needs no serial-to-SD change.
