# FujiDOS with FujiNet-PC

FujiDOS adds FujiNet commands to CoCo BASIC, including network access and disks
mounted through FujiNet-PC. Use the FujiDOS entries under CoCo2/CoCo3 in MAME
or XRoar, or the available trs80gp/OVCC entry for your installation.

## Install on an existing CoCo-Pi card

1. Close emulators and stop FujiNet-PC through **System Services**.
2. Choose **Maintenance: Update Utilities → Apply CoCo-Pi Fixes**.
3. Leave the terminal open while **fix-20261201-01** builds FujiDOS and the
   compatible FujiNet-PC backend. Internet access is required; the first native
   build can take several minutes. A failed fix can be retried.
4. Close and reopen Launcher after the update completes.

The update uses your existing SD card; no reflash or reboot is required.
ROMs go in `/media/share1/roms`, and the example disk is
`/media/share1/EMU/FujiDOS/fdtests.dsk`. Existing ROMs that differ are backed up
before replacement. Customized optional ROM-download settings are retained.

## Start FujiDOS

Start **FujiNet-PC** from **System Services**, then select a **FujiDOS
(FujiNet-PC)** entry. FujiNet-PC and pyDriveWire use the same Becker port 65504;
stop one before starting the other. FujiDOS needs the updated FujiNet-PC backend,
not pyDriveWire. Hardware serial FujiNet firmware is a separate installation.

FujiNet may open CONFIG at boot. On CoCo3, choose RGB or composite if prompted.
Use BREAK to leave CONFIG for BASIC. To try the examples, use CONFIG or the
FujiNet web interface at `http://PI_IP_ADDRESS:8000` to mount
`EMU/FujiDOS/fdtests.dsk` from the **SD** host in drive 0, then enter:

```basic
DIR
RUN "DEMO"
```

Attaching the disk to the emulator's own floppy drive does not mount it in
FujiNet. Save personal programs to a separate writable disk and back it up.
Close the emulator and stop FujiNet-PC through System Services when finished.

## If something goes wrong

If hosts are garbled or CONFIG hangs, stop the guest and check that the matching
FujiNet-PC service owns port 65504. Do not run pyDriveWire at the same time.
Restart FujiNet and the guest after changing servers. The service log is
`~/.local/state/cocopi/fujinet.log`.

Repeat **Apply CoCo-Pi Fixes** after correcting an installation error. Existing
completed fixes are checked and skipped. Versioned runtime backups are under
`~/update/rollback`; media backups are kept beside replaced files. If you need
to use the older backend temporarily, set `FUJINET_COCO_DIST` to its distribution
directory before starting the service; retain both installations for recovery.

CoCo3 FujiDOS reserves physical RAM block `$2F` on machines with at least 512K.
Software that overwrites it can crash BASIC. Use the supplied profiles and save
work before changing cartridge or memory settings.
