# January 1, 2027 — XRoar-AI CoCoSDC / SDC-2 parity fix (2027010101)

Update **2027010101** updates **XRoar-AI** to `a2f5b57a` (`1.14.0`, `fix-20270101-01`, superseding `fix-20261227-01`, `fix-20261227-03`, `fix-20261227-05`, and `fix-20261230-01`) with CoCoSDC / SDC-2 edge-case parity (`$C0` bank select `'0'–'7'`, `$D0 #` disk-set mount, post-exit `'V'` version reply read, continuous streaming resilience across brief latch changes, and RTC invalid-date validation) plus tighter RS-DOS `$FF40–$FF4F` P2 decode for Multi-Pak Interface coexistence, while retaining CoCoIO W5100S parity, `SDCX 1.35` / `SDCX2`, `sdcdos.rom` Bank `@0` binding, and stock flash defaults. Existing settings, disks, and earlier fixes are retained; no reflash is needed.

# December 30, 2026 — XRoar-AI CoCoIO W5100S parity fix (2026123001)

Update **2026123001** updates **XRoar-AI** to `237f509e` (`1.14.0`, `fix-20261230-01`, superseding `fix-20261227-01`, `fix-20261227-03`, and `fix-20261227-05`) to match real CoCoIO Wiznet W5100S hardware behavior on socket `CLOSE` without prior `DISCON` (no-FIN) and register persistence across CoCo soft reset, while retaining CoCoSDC / SDC-2 (`V0215`, `SDCX 1.35` / `SDCX2`, `sdcdos.rom` Bank `@0` binding), CoCoIO MPI coexistence, and stock flash defaults. Existing settings, disks, and earlier fixes are retained; no reflash is needed.

# December 27, 2026 — XRoar-AI SDCX 1.35 fix (2026122707)

Update **2026122707** updates **XRoar-AI** to `5f7eede5` (`1.14.0`, `fix-20261227-05`, superseding `fix-20261227-01` and `fix-20261227-03`) to fix `SDCX 1.35` raw 11-byte FAT 8.3 host lookups that caused `INVALID DISK` when highlighting `.DSK` images in `CoCoSDC / SDC-2` emulation, while retaining `SDC-2` (`V0215`) LFN/`LAUNCHROM` support, `sdcdos.rom` Bank `@0` binding (`fix-20261227-04`), CoCoIO MPI coexistence, and stock flash defaults. Existing settings, disks, and earlier fixes are retained; no reflash is needed.

# December 27, 2026 — CoCoSDC / SDC-2 XRoar-AI + SDC-DOS update (2026122706)

Update **2026122706** updates **XRoar-AI** to `a57aee95` (`1.14.0`) with CoCoSDC / SDC-2 (`V0215`) cartridge emulation, persistent SST39SF010A flash banks (`cocosdc-flash-reset` to revert), streaming, FDC mode, and CoCoIO MPI coexistence (`fix-20261227-03`, superseding `fix-20261227-01`), installs verified **SDC-DOS 1.75 (`sdcdos.rom`)** and updates stock optional ROM download settings (`fix-20261227-04`), and binds `sdcdos.rom` in the stock CoCo 2 and CoCo 3 **CoCoSDC / SDC-2** and **CoCoSDC + CoCoIO (MPI)** profiles under **XRoar (AI-enabled)** (leaving regular `xroar` `1.12.1` menus untouched). Existing settings, disks, and earlier fixes are retained; no reflash is needed.

# December 27, 2026 — CoCoIO XRoar-AI, FujiDOS CoCoIO, and DWX update

Update **2026122703** updates **XRoar-AI** to `dd8bde4d` (`1.14.0`) with CoCoIO / Wiznet W5100S cartridge emulation and Multi-Pak Interface coexistence (`fix-20261227-01`), adds CoCo 2/3 **DECB + CoCoIO (MPI)** and **FujiDOS + CoCoIO (FujiNet-PC, MPI)** profiles under **XRoar (AI-enabled)** (keeping ordinary `xroar` `1.12.1` menus untouched), and refreshes DWX (`7d34fa2`, `fix-20261227-02`) for CoCoIO Rev 1.3 and DHCP timeout fixes. Existing settings, disks, and earlier fixes are retained; no reflash is needed.

# December 23, 2026 — DWX update

Update 2026122301 corrects DWX program loading and filename handling on CoCo 3. Existing settings and earlier updates are retained; no reflash is needed.

# CoCo-Pi updates

## 2026-12-22 — DWX CoCoIO compatibility (2026122204)

- Adds fix `fix-20261222-03` for DHCP and binary-program receive compatibility
  with older and boot-ROM-equipped CoCoIO cartridges.
- Adds DHCP-first static fallback when a static address has been configured;
  public downloads leave that address unset. Machine-local defaults survive
  later managed-media refreshes.
- Repairs option7 diagnostic startup. BIN loading can use SDC-DOS; BASIC files
  over Ethernet still need a separate CoCoIO-aware DOS-ROM.
- Retains server/serial settings, other disks, rollback copies, compiler
  packages and all earlier numbered fixes. The RC6 image stays unchanged.

Update Launcher/build scripts, then **Apply CoCo-Pi Fixes**. Save CoCo work,
remount the updated browser disk or restart pyDriveWire, then reload DWX.
No SD-card reflash is required. [DWX setup](DWX.md).

## 2026-12-22 — Updater compatibility and cancellation (2026122203)

- Recognizes FujiDOS 1.3 with the prepared FujiNet backend, avoiding a needless
  rebuild of an already completed fix.
- Avoids check-mode probes of older scripts that do not support them.
- Ctrl+C cancels the command cleanly and retains completed fixes.
- Retains the prepared ugBASIC 1.18.2 compilers, matching sources and earlier
  numbered fixes. No reflash or reboot is required.

If an older updater starts the redundant FujiNet build, cancel it with Ctrl+C,
reopen Launcher, update Launcher/build scripts, then Apply CoCo-Pi Fixes.
Apply checks all numbered fixes; genuinely missing older components can still
require downloads or compilation. ugBASIC uses the prepared ARM64 binaries.

## 2026-12-22 — ugBASIC 1.18.2 compiler update (2026122202)

- Adds numbered fix `fix-20261222-02` with stable and beta ARM64 compilers for
  CoCo, CoCo 3, Dragon 32 and Dragon 64. No local compiler rebuild is needed.
- Includes matching source/dependency snapshots and pinned build recipes.
- Verifies downloads and sample compilation before installing; keeps rollback
  copies of replaced compilers. Existing BASIC projects and other tools remain.

Update Launcher/build scripts, then **Apply CoCo-Pi Fixes**. No reboot, reflash
or replacement RC6 SD image is required.

## 2026-12-22 — DWX reliability update (2026122201)

- Fixes intermittent DWX BASIC/binary program-launch errors and improves
  CoCoIO binary loading and selection after sorting.
- Adds numbered fix `fix-20261222-01` to install the updated browser disk with
  all six transports and the CoCoIO diagnostic. Optional DOS-ROM installers
  are excluded; CoCoIO BASIC loading needs a separate compatible DOS-ROM.
- Retains DriveWire configuration and personal media; backs up replaced DWX
  disks under `~/update/dwx-before-20261222/`.
- Avoids rerunning the completed legacy utility installer when checking fixes.

Update Launcher/build scripts, then run **Apply CoCo-Pi Fixes**. Save CoCo work,
remount the updated disk or restart pyDriveWire, and reload DWX. No reboot,
reflash or replacement RC6 SD image is required. [DWX user guide](DWX.md).

## December 18, 2026 — DWX, COCOID & MemTest utilities (2026121802)

Adds numbered fix `fix-20261218-01` (`scripts/cocopi-fixes/install-coco-utils.sh`)
to install `DWX.DSK` (with `AUTOEXEC.BAS` running `DWX`), `COCOID.DSK` (`v0.3.0`),
`MEMT12.DSK` (`coco12-memtest`), and `MEMT2023.DSK` (`CoCo3_MemTest2023-8MB` `v1.24`)
into `/media/share1/DW4/UTILS/` and `/media/share1/DW4/DWX/DWX.dsk`, and updates
existing `~/.pydrivewirerc` from `DWTERM.dsk` to `/media/share1/DW4/DWX/DWX.dsk`
with `/media/share1` as the default `dw server setdir` folder. Supersedes `2026121801`.

## December 17, 2026 — pyDriveWire python3 path fix (2026121702)

Updates `linux/pyDriveWire/start_pyDW.sh` and `stop_pyDW.sh` in the Launcher
and adds numbered fix `fix-20261217-02` to update `~/pyDriveWire/start_pyDW.sh`
and `~/pyDriveWire/stop_pyDW.sh` on existing SD cards so they resolve
`"$HOME/.pyenv/versions/3.11.2/bin/python3"` (with a `command -v python3`
fallback) instead of a hardcoded `/home/ron` path. Preserves `.pydrivewirerc`,
FujiDOS 1.3 (`2026121701`), XRoar-AI `c01d303b`, `trs80gp 2.5.9`, existing
guest media, and earlier numbered fixes.

Choose **Maintenance: Update Utilities → Update CoCo-Pi Launcher and Build
Scripts**, then **Apply CoCo-Pi Fixes**. No reboot or reflash is needed.

## December 17, 2026 — FujiDOS 1.3 update (2026121701)

Updates `~/source/make-fujidos.sh` to **FujiDOS 1.3**
(`ec5b42322e988ac3eaaa9583beec2b721a371763`, Becker ROM SHA-256
`4fae784db85f93fda9682416083a17a5c22be4a32c84480c6aa983596d3b6535`) and adds
numbered fix `fix-20261217-01` to rebuild/install FujiDOS 1.3 ROMs on existing
SD cards and refresh the stock optional ROM download locator. Adds `FINFO`,
`FUJIEXP`, and the FujiDOS 1.2 2 MB CoCo 3 GIME-Z power-up fix. Retains
XRoar-AI `c01d303b`, `trs80gp 2.5.9`, existing guest media, preferences, and
earlier numbered fixes.

Choose **Maintenance: Update Utilities → Update CoCo-Pi Launcher and Build
Scripts**, then **Apply CoCo-Pi Fixes**. No reboot or reflash is needed.

## December 16, 2026 — XRoar-AI c01d303b update (2026121602)

Updates the XRoar-AI ARM64 package (`xroarAICoCoPi-1.14.0-gitc01d303b-1.deb`) to
`c01d303b` (rebased onto upstream XRoar `1.13.1`/`master` with `speed.status`/
`speed.set`, `mpi.status`/`mpi.select`, `serial.status`/`serial.read`/`serial.clear`,
CoCo 3 GIME/MMU GDB `monitor` queries, and the GDB `MACHINE_SIGINT` race fix).
Retains `trs80gp 2.5.9`, existing guest media, ROMs, preferences, and earlier
numbered fixes; no reboot or reflash is needed.

## December 16, 2026 — trs80gp 2.5.9 update (2026121601)

Updates `~/source/make-trs80gp.sh` to official `trs80gp 2.5.9` (December 15, 2026)
with pinned SHA-512 verification and adds numbered fix `fix-20261216-01` to
install `trs80gp 2.5.9` on existing 64-bit Raspberry Pi SD cards (retaining the
previous `/usr/local/bin/trs80gp` as `~/source/trs80gp.previous`). Existing guest
media, ROMs, preferences and earlier numbered fixes are retained.

Choose **Maintenance: Update Utilities → Update CoCo-Pi Launcher and Build
Scripts**, then **Apply CoCo-Pi Fixes**. No reboot or reflash is needed.

## December 11, 2026 — Menu visibility follow-up (2026121102)

Keep the selected category and item visible when command previews change height.
Includes the earlier command/session improvements and numbered fixes. Update
Launcher/build scripts and reopen Launcher. Existing media, ROMs and preferences
are retained; no reboot, reflash or emulator rebuild is needed.


## December 11, 2026 — Launcher commands and session cleanup

Update **2026121101** lets you press **C** on an emulator entry to inspect its
complete command. Attract mode resolves commands through the same launch path.
FUZIX, NitrOS-9 EOU, FujiDOS and MC-10 cassette entries have improved preparation,
error reporting and session cleanup. Existing guest disks, ROMs, pyDriveWire
configuration and emulator preferences are retained.

Choose **Maintenance: Update Utilities → Update CoCo-Pi Launcher and Build
Scripts**, then close and reopen the Launcher. Use **Apply CoCo-Pi Fixes** if
earlier numbered fixes are also needed. No new numbered fix, emulator rebuild,
reflash or reboot is required. The CoCo 2 MOOH42 and CoCo 3 FUZIX systems from
December 10 remain included, with their matching source and notices.


## 2026121002 — CoCo 3 FUZIX `-extbas` ROM fix (December 10, 2026)

Fixes `fuzix_launch.py` to pass `-extbas` instead of `-bas` for `coco3.rom` on
CoCo 3 FUZIX profiles (including the 2026121001 FUZIX MOOH42 and XRoar-AI
`4f576ec9` release). Existing guest media and ROMs are preserved; no reflash or
reboot is needed.

## 2026121001 — CoCo 2 MOOH 42-col FUZIX & XRoar-AI 4f576ec9 (December 10, 2026)

Adds CoCo 2 MOOH 42-column FUZIX (SD boot + DriveWire data/clock/terminal) under
CoCo2 (XRoar), alongside the existing CoCo 3 IDE and DriveWire profiles. Updates
the XRoar-AI ARM64 package to `4f576ec9` (fixing the cross-thread VDG mode update
crash during GDB reconnects) and extends the FCC FUZIX builder for MOOH32/42.
Existing guest media and ROMs are preserved; no reflash or reboot is needed.


## 2026120402 — CoCo 3 FUZIX

Separate IDE and DriveWire entries under CoCo3 (XRoar), with a 6809, 512 KB,
RGB 80-column console, DECB tools, BASIC compatibility and text games.
DriveWire provides root/data images, date/time and outbound terminal access.
Apply CoCo-Pi Fixes, then Prepare CoCo 3 FUZIX. Existing guest media is retained;
no reboot or reflash is needed. See [FUZIX](FUZIX.md) for commands and prerequisites.


## 2026120401 — DiskShed 0.6.0 (December 4, 2026)

Adds CoCo FLEX/FUZIX file operations, geometry, supported HDD resizing and
new-image editing. Includes folder transfers, viewer Fit/4:3/PNG controls and
bundled Hot CoCo. Update Launcher/build scripts, then Apply CoCo-Pi Fixes;
fix-20261204-01 builds the utility if needed and checks a current installation.
No reflash or reboot is required. Raspberry Pi 5 with 64-bit CoCo-Pi is supported.
Audio is not included. [Usage and limits](https://coco-pi.net/docs/coco-pi/diskshed).

## 2026120202 — DiskShed 0.5.0 (December 2, 2026)

Expands native picture previews with NIB, HR0–HR3, HRS, ART and PIX, plus VG6,
saved HiColor and Rascan IMG. HiColor frames and NIB palettes are selectable.
File rename saves a verified new image and preserves originals. Update the
Launcher/build scripts, then Apply CoCo-Pi Fixes; fix-20261202-02 rebuilds the
utility if needed. Existing cards need no reflash or reboot. Other Raspberry Pi
models remain unverified for DiskShed; Raspberry Pi 5 is supported.
[Usage and image-format limits](https://coco-pi.net/docs/coco-pi/diskshed).


## 2026120201 — DiskShed (December 2, 2026)

Adds DiskShed 0.4.2 for native disk-image browsing, previews, verified transfers and new-image creation. Apply CoCo-Pi Fixes to install; the initial build requires Internet access. Tested on Raspberry Pi 5. No reboot or reflash required. [DiskShed guide](https://coco-pi.net/docs/coco-pi/diskshed).

## 2026120101 — FujiDOS (December 1, 2026)

Adds FujiDOS profiles and fix-20261201-01 to prepare the compatible FujiNet-PC
Becker backend, ROMs and example disk. Stop FujiNet-PC and emulators, apply
fixes and reopen Launcher. Internet access is required for the first native
build. Stock optional ROM-download settings are updated; custom settings and
existing media are preserved. No reflash or reboot is required.
[Setup and recovery](FUJIDOS.md).

## 2026111401 — Raspberry Pi Launcher refresh — 2026-11-14

Choose **Update CoCo-Pi Launcher and Build Scripts**, then close and reopen
Launcher. The shared helpers and guide are refreshed; both CoCo3 EOU choices
now use **Tandy Color Computer 3 NitrOS-9 EOU w/6309,2MB**. Existing prepared
EOU media, optional emulator display settings and USB DriveWire configuration
are preserved. **Apply CoCo-Pi Fixes** also installs this release and any earlier
missing fixes. This release adds no new numbered fix. No new SD image, media
reset, reflash, reboot or emulator rebuild is required.

This repository and its release channel are for the Raspberry Pi SD distro.
The separate component Installer has its own packages and platform instructions.
[EOU guide](https://coco-pi.net/docs/coco-pi/nitros9-eou).

## 2026111301 — NitrOS-9 EOU for MAME and XRoar — 2026-11-13

Run **Apply CoCo-Pi Fixes**, then reopen the Launcher. The existing Linux
EOU choices now boot a local 6309/2MB system with optional DriveWire disks and
time, manual GShell and outgoing SuperComm. Fix `fix-20261113-01` prepares
separate writable copies when the optional 6309 EOU media is present; otherwise
download EOU and select **Prepare NitrOS-9 EOU (MAME/XRoar)** afterward.

Original media and your existing USB pyDriveWire configuration are preserved.
Ordinary MAME, XRoar and XRoar-AI need no custom builds. Optional incoming
Telnet is manual; repeated reconnect is unsupported. No reboot, reflash or new
SD image is required.
[Preparation, server settings and limitations](https://coco-pi.net/docs/coco-pi/nitros9-eou).

## 2026111103 — bcc09 terminal development tools — 2026-11-11

Run **Apply CoCo-Pi Fixes** to install John Linville's bcc09 0.11.0 through
`fix-20261111-02`. Leave the terminal open while the compiler builds and runs
its checks. Then use `bcc09` in a terminal or VS Code's integrated terminal.

Companion tools are named `bcc09-as09`, `bcc09-ld09`, `bcc09-ar09`,
`bcc09-objdump09`, `bcc09-objcopy09`, `bcc09-nm09` and `bcc09-size09`.
Existing `as09`, `sim6809` and other toolchains are preserved. Installation
stops if one of the new command names belongs to another installation; move
that conflicting command aside deliberately or use a separate prefix.

The compiler, target libraries, manuals and source use a versioned install
layout. No Launcher menu or task is added. No reboot, reflash or new SD image
is required. Failed fixes are not marked complete; retry through the same
update action after correcting the reported error.
[Terminal example](https://coco-pi.net/docs/coco-pi/user-guide#use-bcc09-in-a-terminal).

## 2026111102 — YA-DOS ROM correction — 2026-11-11

Run **Apply CoCo-Pi Fixes**. The initial CHDX update requested
`yados-0.5d.rom`, but the previous ROM archive supplied only an older
`yados.rom`. This could leave CoCo3 at BASIC or CoCo2 with an unusable screen.

Fix `fix-20261111-01` updates the shipped ROM download setting and installs
verified YA-DOS 0.5D when ROMs were already downloaded. It preserves the old
ROMs and backs up the setting. Custom firmware/settings are preserved and
reported for manual attention. If ROMs were not downloaded, **Download ROMs**
now supplies 0.5D. **Update CHDX HDD** also prepares the required firmware.

No HDD redownload, MPI change, reboot or SD-card reflash is needed.
[CHDX setup and recovery](https://coco-pi.net/docs/coco-pi/chdx).

## 2026111101 — CHDX hard-drive browser — 2026-11-11

Choose **Update CoCo-Pi Launcher and Build Scripts**, then reopen the Launcher.
The seven CoCo2/CoCo3 YA-DOS HDD choices now use CHDX 0.1.0 in MAME and XRoar.
Choose **Update CHDX HDD (CoCo HD Explorer)** to install the optional matched
3,280-disk library. YA-DOS 0.5D ROM is separate; DriveWire is not required.

Browse titles, switch title/number order, search prefixes and run BASIC/BIN
programs. Legacy HDDs are preserved; customized CHDX images are backed up
before replacement. The catalog must be rebuilt after library changes. No
reboot or SD-card reflash is needed, and no new numbered system fix is added.
[Setup and controls](https://coco-pi.net/docs/coco-pi/chdx).

## 2026110603 — MCX128 firmware and curated builders — 2026-11-06

Run **Apply CoCo-Pi Fixes**. New `fix-20261106-03` prepares the verified16KB
MCX128 raw ROM for XRoar from ROM files you already downloaded. It preserves
MAME ZIPs and existing custom raw ROM files. If ROMs have not been downloaded,
the optional step is deferred and a future DownloadROMs run prepares it.

The MC-10 MCX128 entry should show its boot menu. Choose1 or2 and allow
initialization before typing BASIC commands. No emulator rebuild, reboot or
SD card reflash is required. The Launcher audit detects ZIP-only firmware gaps.

The manual `make-ALL-packages.sh` includes stable ugBASIC and PL/M-09 and selects
BASIC-To-6809 for ARM64 or x86_64. Optional omitted builders remain optional;
the optional RAMCHK64 helper has a corrected prerequisite message. Earlier
TNFS/printer/development-tool fixes remain recognized when already complete.

## 2026110601 — RC6 numbered additions — 2026-11-06

Run **Apply CoCo-Pi Fixes**; leave the terminal open until it finishes.
No reboot or SD card reflash is required.

- `fix-20261106-01` disables unwanted automatic USB printer setup while
  preserving CUPS and manual printing. Restore automatic setup with
  `sudo systemctl unmask configure-printer@.service`; a later Apply Fixes run
  will enforce the disabled default again.
- `fix-20261106-02` installs MC6801 tools v1.2.0 and PL/M-09 0.4.2 with
  native regression checks, manuals/runtime hooks and recorded provenance.
  Commands include `as01`, `ld01`, `ar01`, `objdump01`, `objcopy01`, `nm01`,
  `size01`, `plmc`, `srec2flex` and `plm09-sim6809`. An existing unrelated
  `sim6809` command is preserved. Previous source trees are retained as backups.
- Reusable build helpers are in `~/source/make-mc6801-tools.sh` and
  `~/source/make-plm09.sh`; use `--help` for separate staging/prefix options.
- The earlier TNFS fix is skipped when already complete. New fixes arrive via
  the update menu; the original RC6 SD archive remains unchanged.

## 2026110508 — Community Edition 2026.11 RC6 — 2026-11-05

- Updated native build scripts for stable ugBASIC1.18.1, ToolShed2.6.1,
  CMOC0.1.100 and QB64pe4.7.0-GLFW, with separate build workspaces.
- Official Linux ARM64 BASIC-To-6809 prebuilt installation, matching libraries,
  native IDE selection and maintained system assembler/disk helpers.
- This menu update refreshes build scripts; it does not automatically rebuild
  installed compilers. The RC6 SD image includes the native tool versions above
  and BASIC-To-6809 5.50. Image availability is shown on coco-pi.net.
- Numbered TNFS fix remains recognized when already bundled or installed.

## 2026110507 — Community Edition 2026.11 RC5 — 2026-11-05

- Dedicated CoCo-Pi update channel and stable installed menu entry points.
- TNFS v26.1015.1 with a pinned native Linux build, clear startup errors and
  reliable Start/Status/Stop controls. Read-only sharing remains the default.
- Release change lists, numbered fix reporting, completed-update journal and
  versioned runtime rollback archives. Matching releases leave local edits alone.
- Existing MAME0.289, XRoar1.12.1 and XRoar-AI packages remain selected.

Image availability and Raspberry Pi OS version details are listed on coco-pi.net.

## Earlier community updates — 2026-11-05

2026110504 installed the missing TNFS daemon and refreshed its build recipe.
2026110505 fixed process control after a rebuild and rejected malformed process
records. 2026110506 is the migration update from the former Installer channel.
