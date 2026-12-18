---
title: "RK3318 Armbian: Turn an H96 Max TV Box Into a Linux Server"
description: "I turned an H96 Max RK3318 TV box into a Debian server with Armbian and the Multitool. Every step, error and fix from my own install, with real photos."
author: oceanofanything
date: 2027-01-15 09:00:00 +0530
categories: [Self-Hosting, Linux]
tags: [armbian, rk3318, android tv box, linux server, debian, arm64, homelab, self-hosted, single board computer, h96 max]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-15-rk3318-tv-box-armbian-home-server-images@main/2027-01-15-rk3318-tv-box-armbian-home-server.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-15-rk3318-tv-box-armbian-home-server-images@main/thumb-800w.webp
  alt: "An H96 Max RK3318 board sealed in a hardware-store blister pack, with a card that reads TV box to Linux server and a 5 V only warning"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
hub: self-hosted-automation
---

Yes, an H96 Max with a Rockchip RK3318 can run Armbian and work as a small Linux server. The route is the community **rk3318-box** Armbian image, written to the internal eMMC by Paolo Sabatino's **RK3318/RK3328 Multitool**, which boots from a microSD card. You need a 5 V supply that gives 2 A or more, an Ethernet cable, and an evening. The popular Amlogic guides (ophub images, the toothpick reset, `armbian-install`) are written for a different chip family, and their steps don't match an RK3318 box.

I did this on 17 and 18 December 2026 with a box whose power adapter was long gone. Everything below happened on my desk: the photos are mine, the errors are the ones I hit, and the versions are the ones I installed. Sources are the [Armbian forum thread for RK3318/RK3328 TV boxes](https://forum.armbian.com/topic/26978-csc-armbian-for-rk3318rk3328-tv-box-boards/), the [official rk3318-box board page](https://www.armbian.com/boards/rk3318-box/) and the [Multitool source](https://github.com/paolosabatino/multitool). More self-hosting builds are on the [self-hosted automation hub](/self-hosted-automation/).

## TL;DR

- Check the chip first. The bottom label on mine says **CPU: RK3318**. Amlogic (S905X, S905X3) boxes need a different image and a different install.
- Download the Multitool (`multitool-rk3318.xz`, about 72 MB) and the Armbian image from the official board page. I used Debian 13 trixie minimal, kernel 6.18.64.
- Write the Multitool to a microSD with **Rufus**. balenaEtcher failed at 76% for me.
- Boot the box from the card once before copying the Armbian image, or Windows says the card is full.
- In the Multitool, run **Backup flash**, then **Burn image to flash** onto `mmcblk2`.
- **Check the backup file.** Mine was cut off because the 8 GB card filled up, and the Multitool still said "Backup has been completed!". Use a card at least as big as the eMMC.
- First boot, then `rk3318-config`: I chose the 1.1 GHz profile, no eMMC DDR or HS200, and `led-conf1` for a V1.x board.
- Result: genuine 4 GB RAM and 32 GB eMMC, Armbian v26.11 rolling, kernel 6.18.68 after one upgrade, 62 to 65 °C with the stock heatsink.

## What you need

| Item | What I used | Notes |
|---|---|---|
| TV box | H96 Max, RK3318, 4 GB / 32 GB, Android 10 | Board marked RK3318_V1.2, 2018.11.23 |
| microSD card | 8 GB | Enough to install. Too small for a full backup, see below |
| Power | Xiaomi 5 V 3 A charger, homemade USB-A to barrel cable | 5 V only, 2 A or more, centre positive |
| Network | Ethernet to the router | Wi-Fi left off |
| Admin PC | Windows laptop with Rufus and an SSH client | PowerShell's `ssh` is enough |
| Monitor and keyboard | HDMI monitor, USB keyboard | Only for the Multitool and first boot |

## Step 1: identify the chip and the board

The box and its label told me most of what I needed. The underside reads H96Max, CPU RK3318, Android 10.0, 4 GB RAM, 32 GB ROM. Around the back are AV, HDMI, Ethernet and the DC jack. The side has the microSD slot, one USB 2.0 and one blue USB 3.0 port.

![H96 Max TV box: the top with its logo, the bottom label listing CPU RK3318, 4 GB RAM and 32 GB ROM, and the rear and side ports](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-15-rk3318-tv-box-armbian-home-server-images@main/box-outside.webp){: width="1600" height="2082" }

This matters because most "TV box to Linux" guides online target Amlogic chips and use [ophub/amlogic-s9xxx-armbian](https://github.com/ophub/amlogic-s9xxx-armbian). That project does list a few Rockchip boards, including one RK3318 device (RX3318-Box), but its images and install steps are not the community rk3318-box route, and the generic Amlogic steps (USB stick boot, toothpick in the AV port, `armbian-install`) don't apply to an H96 Max.

Labels on cheap boxes can lie. Sellers sometimes advertise 4/32 on a 2/16 board. Mine turned out to be honest, and Linux confirmed it later: 3.87 GiB of RAM and a 29 GB root filesystem.

## Step 2: what's on the board

I opened the case to check the power input and look for a serial header. Here is the top side.

![Top of the H96 Max RK3318 board with numbered markers on the SoC heatsink, Wi-Fi module, RAM, eMMC, input capacitor, UART pads, USB 3.0, microSD slot and board marking](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-15-rk3318-tv-box-armbian-home-server-images@main/board-top.webp){: width="1200" height="1600" }

1. RK3318 SoC (quad Cortex-A53, Mali-450) under a finned aluminium heatsink with a thermal pad. No fan.
2. SP2734C Wi-Fi and Bluetooth module. `rk3318-config` later identified it as Broadcom BCM4334, compatible with AmPak AP6334.
3. and 4. Samsung DDR3 chips (four on this side).
5. The eMMC, the 32 GB internal storage that Linux calls `mmcblk2`.
6. A 100 µF 10 V capacitor next to the DC jack. A 10 V rating on the input confirms this board takes 5 V. Feeding it 12 V would exceed it.
7. Four round pads next to the microSD slot, very likely the UART serial console. Rockchip consoles run at 1,500,000 baud. I didn't need it.
8. The blue USB 3.0 port, the best place for an external disk.
9. The microSD slot the Multitool boots from.
10. The board marking RK3318_V1.2 2018.11.23. This decides the LED config in step 9. The Ethernet transformer is stamped 2021, so the unit was built years after the board was designed.

The underside holds the other half of the RAM and the factory sticker.

![Underside of the RK3318 board with markers on a Samsung K4B4G0446B RAM chip, the factory sticker, an empty QFN footprint, the U.FL antenna lead, the front display driver, an AMS1117 regulator and four pads](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-15-rk3318-tv-box-armbian-home-server-images@main/board-bottom.webp){: width="1200" height="1361" }

1. Samsung K4B4G0446B DDR3. Each chip is 4 Gb (512 MB), four per side, eight in total: 4 GB.
2. The factory sticker "3318 C0719 QC2 4+32+2734C": RK3318, 4 GB RAM, 32 GB storage, SP2734C Wi-Fi.
3. An empty QFN footprint, probably an alternative Wi-Fi chip position.
4. The second antenna, on a U.FL lead.
5. A 16-pin chip near the edge, most likely the front clock display driver. The display stays blank under Linux unless you set up something like OpenVFD.
6. An AMS1117 linear regulator.
7. Four more pads.

## Step 3: power, safely

The original adapter was lost, so this took longer than the install. The box needs **5 V DC, centre positive, 2 A or more**. Never connect 9, 12 or 19 V.

![Three power adapters checked for the box: a 5 V 1 A barrel adapter, its plug, and a Xiaomi 5 V 3 A phone charger](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-15-rk3318-tv-box-armbian-home-server-images@main/power-adapters.webp){: width="1600" height="705" }

- A T&W 5 V 1 A adapter with the right barrel plug. Correct voltage, but 1 A is too weak. I used it only for a quick power-on test.
- The old laptop's HP charger, 18.5 to 19 V. It would destroy the board. It stayed in the drawer.
- A Xiaomi MDY-16-EP phone charger: 5 V 3 A normal output, fast charge up to 33 W. This became the supply.

I cut a USB-A cable, connected red to the barrel's centre pin and black to the sleeve, and insulated the green and white data wires. With the data lines disconnected, the charger can't negotiate a fast-charge voltage, so it stays at 5 V. Use the charger's USB-A port for this. A cut USB-C to USB-C cable gives no power at all without a 5.1 kΩ resistor on the CC line.

![Testing the homemade cable: a Themisto TH-M98 multimeter reads 5.35 V at the barrel plug, then the cable plugged into the Xiaomi charger and the box](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-15-rk3318-tv-box-armbian-home-server-images@main/power-test.webp){: width="1600" height="1840" }

The meter read **5.35 V DC, centre positive**, which is normal for a 5 V charger with no load. The box powered up and its front display showed the time, with one segment glitching on the first digit.

![The box powered on with the homemade cable, its front display showing the time](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-15-rk3318-tv-box-armbian-home-server-images@main/power-on.webp){: width="1600" height="456" }

## Step 4: why Android had to go

Android 10 booted to the H96 launcher on my monitor, with the date stuck on a Monday in June because the box has no clock battery. It lagged, and it crashed and rebooted every time I joined Wi-Fi, even on the 3 A supply.

![The bare board running, and the Android 10 H96 launcher on an HDMI monitor before the wipe](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-15-rk3318-tv-box-armbian-home-server-images@main/android-before.webp){: width="1600" height="692" }

Later the Multitool ran a 35-minute backup without a single restart, so the power and hardware were fine. The crashes came from Android, most likely its Wi-Fi driver.

There is a second reason to wipe these boxes. In June 2025 the FBI warned about [BADBOX 2.0](https://www.ic3.gov/PSA/2025/PSA250605), a botnet of infected TV streaming boxes and other cheap devices, some compromised before they reach the buyer. I don't know whether mine was affected. Replacing the firmware with an image built from public sources removes the question.

## Step 5: download the right images

Two files, both from the official sources:

1. **Multitool**: `multitool-rk3318.xz` from the link in the [forum thread](https://forum.armbian.com/topic/26978-csc-armbian-for-rk3318rk3328-tv-box-boards/). My download was 75,272,020 bytes and unpacks to a 512 MiB image. 7-Zip's "Test archive" reported no errors.
2. **Armbian**: from the [rk3318-box board page](https://www.armbian.com/boards/rk3318-box/). I picked Debian 13 (trixie) minimal, 352 MB: `Armbian_community_26.11.0-trunk.137_Rk3318-box_trixie_current_6.18.64_minimal.img.xz`. The page also offers Ubuntu 26.04 minimal and an Ubuntu Xfce desktop.

![An unofficial GitHub release offering an old Armbian 23.08 bookworm build, and the official Armbian RK3318 Box board page with current images](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-15-rk3318-tv-box-armbian-home-server-images@main/images-download.webp){: width="1600" height="1537" }

Search results also surface third-party GitHub repos with RK3318 builds. The one I found shipped Armbian 23.08 with kernel 6.3. Skip those: they are years behind and you can't verify who built them. The board page lists Paolo Sabatino as maintainer and offers rolling images with kernel 6.18.

Debian or Ubuntu makes almost no speed difference here, since both use the same Armbian kernel. I chose Debian minimal because it is lean and recent community builds use it. Plain Debian or Ubuntu installers won't boot at all: ARM TV boxes have no UEFI, so they need a board-specific U-Boot, device tree and kernel, which is what Armbian adds.

## Step 6: write the Multitool to the microSD

A USB stick won't do. The Multitool runs from microSD.

balenaEtcher failed at 76% with "The writer process ended unexpectedly". The file wasn't the problem: the size matched and 7-Zip tested it clean.

![balenaEtcher failing at 76 percent while writing the Multitool, next to the 7-Zip archive test](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-15-rk3318-tv-box-armbian-home-server-images@main/flash-etcher-fail.webp){: width="1600" height="462" }

[Rufus](https://rufus.ie/) 4.16 portable worked first time. Select the card, select `multitool-rk3318.xz` directly (no need to extract it) and press Start. It finished with status READY in 34 seconds, and the card came back as a drive named MULTITOOL.

![Rufus 4.16 writing the Multitool xz file to an 8 GB microSD card and finishing with status READY](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-15-rk3318-tv-box-armbian-home-server-images@main/flash-rufus.webp){: width="1600" height="1487" }

## Step 7: the "not enough space" error

Copying the Armbian image onto the MULTITOOL drive failed: 349 MB free, 3.03 MB short.

![Windows dialog: There is not enough space on MULTITOOL. You need an additional 3.03 MB to copy these files](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-15-rk3318-tv-box-armbian-home-server-images@main/card-full.webp){: width="1600" height="800" }

The Multitool grows its partition to fill the card on first boot. Put the card in the box, power on, wait for the Multitool menu, choose Shutdown, then copy the `.img.xz` file into the `images` folder on the card. It fits easily after that.

## Step 8: back up Android, then burn Armbian

With the card in, the box boots straight into the Multitool. My build header read `Build: d7dc392`, dated 16 April 2026. Accept the licence screen.

**Backup flash** saves the whole eMMC to the card as a compressed file. Pick the internal device (`mmcblk2`, the eMMC). Mine took about 35 minutes and ended with "Backup has been completed!".

![Multitool licence screen, the Backup flash device picker showing mmcblk2, the progress bar, and the Backup has been completed message](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-15-rk3318-tv-box-armbian-home-server-images@main/multitool-backup.webp){: width="1600" height="1319" }

**Burn image to flash** writes Armbian. Pick `mmcblk2` as the target and the Armbian `.img.xz` as the image. It decompresses on the fly and ends with "Image has been burned to device mmcblk2". Shut down, take the card out, power on, and the box boots Armbian from the eMMC.

![Multitool Burn image to flash: picking the eMMC target and the Armbian image, the progress screen, and Image has been burned to device mmcblk2](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-15-rk3318-tv-box-armbian-home-server-images@main/multitool-burn.webp){: width="1600" height="1024" }

The forum also suggests booting Armbian from the SD card first to test the board before touching the eMMC. I went straight to the eMMC because I had the backup. As the next section shows, I shouldn't have trusted it.

## The backup that said "completed" but wasn't

When I copied the backup to my PC and tested it, gzip stopped short:

```bash
gzip -t tvbox-backup.gz
# gzip: tvbox-backup.gz: unexpected end of file
```

The file was 7.29 GB, which is about all an 8 GB card holds after the Multitool's own space. Decompressing what was there gave 15.7 GiB of the 29 GiB eMMC. The partition table, bootloader and every Android system partition (boot, recovery, super) were whole. Only `userdata`, which held my apps and settings, was cut off. The card had filled up partway through.

So why did the Multitool say it had finished? In [multitool.sh](https://github.com/paolosabatino/multitool/blob/master/sources/multistrap/multitool.sh) (I checked the current source on 18 December 2026), the backup is one shell pipeline:

```bash
(pv -n "/dev/$BLK_DEVICE" | pigz | dd of="$BACKUP_PATH" ... 2>/dev/null) 2>&1 | dialog --gauge ...
ERR=$?
```

`$?` holds the exit status of the last command in a pipeline, which is `dialog`, the progress bar. The script doesn't set `pipefail`, and `dd`'s own "No space left on device" message is sent to `/dev/null`. When `dd` fails, the progress bar still closes normally and the script prints "Backup has been completed!". The restore function uses the same pattern. I reported it to the maintainer with a suggested fix as [issue #15](https://github.com/paolosabatino/multitool/issues/15).

What to do about it:

- **Use a card at least as large as the eMMC.** For a 32 GB eMMC, a 32 GB card is the safe size, because how well it compresses depends on how full Android was.
- **Test the file before you burn anything.** On Linux or Git Bash, `gzip -t` prints nothing when the file is intact. On Windows, 7-Zip's Test archive does the same job.
- **Compare sizes.** If the backup is about the size of the free space on the card, it was cut off.

If your backup is already truncated, all is not lost. The system partitions sit at the start of the eMMC, so they are usually whole, and `userdata` is the partition a factory reset wipes anyway. I made a system-only copy from mine: the first 3834 MiB plus some empty space, checked readable. I haven't test-restored it yet.

## Step 9: first boot and the errors it threw

Armbian logs in as root automatically on the console and starts the first-login setup: create a root password, then a daily user (mine is `tvbox`, with sudo). It shows the LAN IP on the welcome screen and warns that this is a Developer Preview build, which is expected for rolling community images.

![Armbian first boot on the HDMI console: automatic root login, the setup prompts, the Developer Preview warning, and the failed timezone step](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-15-rk3318-tv-box-armbian-home-server-images@main/first-boot.webp){: width="1600" height="913" }

Then it went wrong. It printed "Detected timezone: null", failed to set the timezone, and appeared to hang at "Generating locales". I pressed Ctrl+C. That broke two things I fixed later: the `tvbox` password and `/etc/locale.gen`.

From the laptop, `ssh tvbox@<box-ip>` gave "Permission denied" three times, but `ssh root@<box-ip>` worked. The Armbian login banner showed kernel 6.18.64, 3.87 GiB of RAM, 29 GB of storage and a CPU at 65 °C.

![PowerShell SSH: permission denied for the tvbox user, then a working root login showing the Armbian community banner with kernel, memory, storage and temperature](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-15-rk3318-tv-box-armbian-home-server-images@main/ssh-login.webp){: width="1600" height="1581" }

As root, reset the user's password:

```bash
passwd tvbox
```

Then set the timezone. I got it wrong several times: zone names are case sensitive and can't contain spaces, so `Asia/ kolkata` fails with "Too many arguments". The working form:

```bash
timedatectl set-timezone Asia/Kolkata
date
```

![Failed timezone attempts with spaces and lowercase, then timedatectl set-timezone Asia/Kolkata and date showing IST](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-15-rk3318-tv-box-armbian-home-server-images@main/timezone.webp){: width="1600" height="475" }

## Step 10: rk3318-config, the settings that matter

```bash
sudo rk3318-config
```

It detects the chip, eMMC and Wi-Fi, then asks three things. My answers:

- **SoC speed: RK3318 at 1.1 GHz** ("slower but safer"). The other options run at 1.3 GHz. With only a passive heatsink and 65 °C during setup, I picked stability. With a fan I'd try 1.3 GHz later.
- **eMMC extra modes: none.** I left the DDR and HS200 overlays off. One forum user reported freezes with HS200.
- **Board config: `rk3318-box-led-conf1`**, the generic option for RK3318_V1.x boards, which matches the V1.2 marking.

![rk3318-config detecting the RK3318 chip and BCM4334 Wi-Fi, the board configuration list with led-conf1 selected, and the overlays enabled message](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-15-rk3318-tv-box-armbian-home-server-images@main/rk3318-config.webp){: width="1600" height="1470" }

It enabled the overlays `rk3318-box-led-conf1` and `rk3318-box-wlan-ap6334`. Reboot to apply. After that, `ssh tvbox@<box-ip>` worked.

## Step 11: upgrade, and fix the broken locale

```bash
sudo apt update && sudo apt full-upgrade -y
```

36 packages upgraded, a 252 MB download, including a new kernel (6.18.68), new U-Boot, the board support package and armbian-config. Don't power off while the kernel or U-Boot packages are installing.

![apt full-upgrade on the box: 36 packages upgraded including the kernel, U-Boot and board support package](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-15-rk3318-tv-box-armbian-home-server-images@main/upgrade.webp){: width="1600" height="514" }

It ended with "Errors were encountered while processing: locales". Running `sudo dpkg --configure -a` showed why: the interrupted first-login setup had left `/etc/locale.gen` corrupted, so the locale generator was reading comment text as locale names and trying to build every locale. I replaced the file with the one locale I need and finished the configuration:

```bash
echo "en_US.UTF-8 UTF-8" | sudo tee /etc/locale.gen
sudo dpkg --configure -a
sudo update-locale LANG=en_US.UTF-8
cat /etc/default/locale
```

![The locales error after the upgrade, dpkg reading the corrupted locale.gen, the one-line fix, and Generation complete](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-15-rk3318-tv-box-armbian-home-server-images@main/locale-fix.webp){: width="1600" height="946" }

Type `update-locale LANG=en_US.UTF-8` as one line. I split it over two lines the first time, which runs `update-locale` with no argument and then sets a shell variable that changes nothing.

A second `full-upgrade` reported nothing left to do. After a reboot the banner showed kernel 6.18.68, memory use at 4% of 3.87 GiB, and the CPU at 62 °C.

## Step 12: lock it down

The box sits on the LAN with SSH open, so before giving it a job:

1. **Change the root password** if you typed a short one during setup, as I did: `sudo passwd root`.
2. **Use SSH keys** for your daily user, then turn off password logins for root:

```bash
# on your PC
ssh-keygen -t ed25519
ssh-copy-id tvbox@<box-ip>   # on Windows, append the .pub file to ~/.ssh/authorized_keys on the box instead
# on the box, in /etc/ssh/sshd_config
PermitRootLogin prohibit-password
```

Then `sudo systemctl restart ssh`, and test a new session before closing the old one.

3. **Give it a fixed address.** The easiest way is a DHCP reservation for the box's MAC address in your router. `ip -br link` shows the interface and MAC. A static IP on the box works too, but a typo in the gateway locks you out of a headless machine.

## How it runs, and what the maintainer says

On the 1.1 GHz profile with the stock heatsink and no fan, I saw 62 °C just after boot and 65 °C during setup. Idle memory use is about 4% of 3.87 GiB. Ethernet is a 100 Mbps port. I haven't measured power draw or run benchmarks yet; a USB power meter is next on the list.

Be honest with yourself about the hardware. The forum thread's maintainer describes the RK3318 as probably a lower-binned RK3328 with high current leakage, notes that eMMC failures are common on these boxes, and advises not buying one on purpose. That matches my view: worth it for a box you already own, not worth buying. A Raspberry Pi or a used mini PC is better supported for not much more money. If you are weighing small boards for an AI agent rather than a file server, I compared that hardware in [PicoClaw vs OpenClaw on Raspberry Pi](/posts/picoclaw-vs-openclaw-raspberry-pi-hardware/).

Wi-Fi should work through the AP6334 overlay, and the forum lists SDIO Wi-Fi as working. I haven't tested it, because a server belongs on Ethernet.

## Going back to Android

Boot the Multitool card again and choose **Restore backup**, pointing it at your backup file. Given the exit-status problem above, test the backup with `gzip -t` first, and treat "completed" on screen as a hint rather than proof. If you have no backup, H96 Max firmware files circulate online, but you'd have to trust an unknown uploader with the same supply chain risk as before.

## Parts I salvaged for it

A dead HP Compaq Presario CQ42 laptop gave up the parts that matter for a small server.

![The dead HP Compaq Presario CQ42 donor laptop, closed, open and partly taken apart](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-15-rk3318-tv-box-armbian-home-server-images@main/donor-laptop.webp){: width="1600" height="1113" }

Useful: the 5 V CPU fan with its heatpipe, which can run from a USB port and blow across the heatsink (and might make the 1.3 GHz profile safe), the webcam module for a MotionEye camera later, and above all the Toshiba 2.5-inch SATA disk, which goes on the blue USB 3.0 port through a USB to SATA adapter.

![Salvaged parts worth keeping: the laptop CPU fan and heatpipe, and the webcam module with its cable](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-15-rk3318-tv-box-armbian-home-server-images@main/donor-useful.webp){: width="1600" height="1775" }

Not usable: the DDR3 SO-DIMM RAM (the box's RAM is soldered) and the half mini-PCIe Wi-Fi card (no slot for it).

![Parts the box can't use: DDR3 laptop RAM sticks and a half mini-PCIe Wi-Fi card](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-15-rk3318-tv-box-armbian-home-server-images@main/donor-not-usable.webp){: width="1600" height="1187" }

The 14-inch LG LP140WH1 panel (1366 by 768, 40-pin LVDS, LED backlight) could become a monitor with an HDMI to LVDS controller board, but the kits cost more than I wanted to spend, so it's parked.

![The LG LP140WH1 14-inch laptop panel removed from the donor, with its labels and LVDS connector](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-15-rk3318-tv-box-armbian-home-server-images@main/donor-screen.webp){: width="1600" height="2238" }

## What I'll run on it

I don't want it as a DNS ad blocker. The shortlist: a Samba file server on the salvaged disk, Jellyfin for direct play only (this chip is weak at transcoding), WireGuard or Tailscale, or a small automation box. For automation, my [n8n installation guide](/posts/how-to-self-host-n8n-installation-guide/) covers the setup, and [running n8n in production with PostgreSQL and backups](/posts/n8n-production-postgresql-queue-mode-backups/) covers what changes once it matters. With 4 GB of RAM, one light service at a time is the honest limit. A full mail server would be too much for it; [the email servers I compared](/posts/best-self-hosted-email-server/) mostly want a VPS anyway.

## FAQ

### Can an RK3318 TV box run Armbian?

Yes. Armbian has an official community board page for "rk3318-box" with rolling Debian and Ubuntu images on kernel 6.18. You install it with the RK3318/RK3328 Multitool from a microSD card.

### Do Amlogic guides work on an H96 Max with RK3318?

No. The H96 Max name is used on both Amlogic and Rockchip boxes. Check the CPU line on the bottom label or in Android's settings. RK3318 boxes use the rk3318-box image and the Multitool, not the Amlogic install flow.

### What power supply does the H96 Max need?

5 V DC, centre positive, at least 2 A. A 1 A adapter is too weak for the install. Never use a laptop charger. A phone charger's USB-A port with a cut cable works if the data wires are left disconnected.

### Does Wi-Fi work under Armbian on RK3318?

The forum lists SDIO Wi-Fi as working, and `rk3318-config` enables the right overlay for the AP6334-compatible chips. I left it untested and used Ethernet.

### Can I boot Armbian from a USB stick?

Use microSD for the Multitool. The forum's notes give the mainline U-Boot boot order as SD card, then USB OTG, then eMMC, but the Multitool and its install flow are built around the SD card.

### Is it worth buying an RK3318 box for a home server?

No. Use one you already have. The maintainer warns about high-leakage chips and frequent eMMC failures, and a Raspberry Pi or used mini PC costs little more with far better support.

An old TV box with a dead adapter is now a 4 GB Debian server on my LAN. The one change I'd make if I did it again is a 32 GB microSD card from the start, and a `gzip -t` before burning anything.
