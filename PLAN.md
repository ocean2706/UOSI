# UOSI — Simplified Implementation Plan

> Universal OS Installer for **KVM (disk images)**, **Incus**, and **LXC**, deploying from **online** repositories or **local ISO** packages.

---

## 1. Sources (`--source`)
- **`online`**: Bootstrap rootfs directly from upstream mirrors (`dnf --installroot`, `debootstrap`, `pacstrap`, or `apk`).
- **`iso`**: Mount local `.iso` (loopback), extract `squashfs`/RPM/DEB packages offline, and install into target rootfs.

## 2. Targets (`--target`)
- **`kvm`**:
  - Create sparse `qcow2` (or `raw`) disk image (`qemu-img create`).
  - Partition (GPT: EFI System Partition + root), format (`ext4`/`xfs`/`btrfs`), mount via `qemu-nbd` / `losetup`.
  - Populate rootfs, install **GRUB 2** (UEFI + BIOS), generate `/etc/fstab`, and inject `cloud-init` / firstboot network & SSH keys.
- **`incus` / `lxc`**:
  - Build clean `rootfs/` (no kernel/bootloader needed), strip caches, package `rootfs.tar.xz` + `metadata.yaml` for direct `incus image import` or `lxc-create`.

## 3. CLI (`uosi.py`)
Single Python 3 entry point:
```bash
python3 uosi.py --distro fedora --version 43 --source online --target kvm --out fedora43.qcow2
python3 uosi.py --distro debian --version bookworm --source iso --iso-path ./debian.iso --target incus --out debian-incus.tar.xz
```
