# UOSI — Universal OS Installer

Simplified universal OS installer for Linux distributions, designed for **KVM virtualization (disk images)**, **Incus**, and **LXC**, deploying from **online** repositories or **local ISO** packages.

## Supported Sources
- **Online:** `dnf --installroot`, `debootstrap`, `pacstrap`, `apk`
- **Local ISO:** Loopback-mounted `.iso` with offline `squashfs` / RPM / DEB extraction

## Supported Targets
- **KVM (`qcow2` / `raw`):** GPT + EFI/BIOS partitioning, **GRUB 2** bootloader, `/etc/fstab`, and `cloud-init` / firstboot provisioning
- **Incus / LXC:** Clean `rootfs.tar.xz` + `metadata.yaml` ready for `incus image import` or `lxc-create`

## Quick Start
```bash
python3 uosi.py --distro fedora --version 43 --source online --target kvm --out fedora43.qcow2
python3 uosi.py --distro debian --version bookworm --source iso --iso-path ./debian.iso --target incus --out debian-incus.tar.xz
```

See [PLAN.md](PLAN.md) for the implementation roadmap.
