#!/usr/bin/env python3
"""UOSI — Simplified Universal OS Installer for KVM, Incus, and LXC."""

import argparse
from pathlib import Path


def main():
    ap = argparse.ArgumentParser(description="UOSI: build KVM disk images or Incus/LXC rootfs from online or ISO sources.")
    ap.add_argument("--distro", required=True, help="Target distro (fedora, debian, ubuntu, arch, alpine)")
    ap.add_argument("--version", default="latest", help="Distro version/release")
    ap.add_argument("--source", choices=["online", "iso"], default="online", help="Package source")
    ap.add_argument("--iso-path", type=Path, help="Path to local ISO (required when --source iso)")
    ap.add_argument("--target", choices=["kvm", "incus", "lxc"], required=True, help="Output target")
    ap.add_argument("--size", default="20G", help="Disk size for KVM target (default: 20G)")
    ap.add_argument("--out", type=Path, required=True, help="Output file path")
    args = ap.parse_args()

    if args.source == "iso" and not args.iso_path:
        ap.error("--iso-path is required when --source iso")

    print(f"[UOSI] distro={args.distro}:{args.version} source={args.source} target={args.target} -> {args.out}")
    print("[UOSI] Ready for stage implementation (bootstrap -> rootfs -> target packaging).")


if __name__ == "__main__":
    main()
