"""Remove hidden metadata from the pictures in img/ and docs/.

    python tools/remove-picture-metadata.py           change the files
    python tools/remove-picture-metadata.py --check   only report, change nothing

Works on WebP and PNG. It drops the metadata blocks (content credentials,
EXIF, XMP, text notes) and copies every other block byte for byte, so the
picture itself does not change. Needs Python 3.8 or later and no packages.
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FOLDERS = ["img", "docs"]
WEBP_DROP = {b"C2PA", b"EXIF", b"XMP "}
PNG_DROP = {b"caBX", b"eXIf", b"iTXt", b"tEXt", b"zTXt"}
PNG_START = b"\x89PNG\r\n\x1a\n"


def clean_webp(data):
    """Return the file without its metadata blocks, and the names dropped."""
    if len(data) < 12 or data[:4] != b"RIFF" or data[8:12] != b"WEBP":
        raise ValueError("not a WebP file")
    end = 8 + int.from_bytes(data[4:8], "little")
    if end > len(data):
        raise ValueError("file is cut short")
    out, dropped, at = bytearray(), [], 12
    while at < end:
        if at + 8 > end:
            raise ValueError("damaged block")
        name = data[at:at + 4]
        size = int.from_bytes(data[at + 4:at + 8], "little")
        if at + 8 + size > end:
            raise ValueError("damaged block")
        block = bytearray(data[at:at + 8 + size])
        if size % 2:
            block += b"\0"
        if name in WEBP_DROP:
            dropped.append(name.decode().strip())
        else:
            if name == b"VP8X":
                block[8] &= ~0x0C & 0xFF  # no EXIF or XMP block follows any more
            out += block
        at += 8 + size + size % 2
    if not dropped:
        return data, dropped
    return b"RIFF" + (len(out) + 4).to_bytes(4, "little") + b"WEBP" + bytes(out), dropped


def clean_png(data):
    """Return the file without its metadata blocks, and the names dropped."""
    if not data.startswith(PNG_START):
        raise ValueError("not a PNG file")
    out, dropped, at, name = bytearray(PNG_START), [], len(PNG_START), b""
    while name != b"IEND":
        if at + 12 > len(data):
            raise ValueError("file is cut short")
        name = data[at + 4:at + 8]
        end = at + 12 + int.from_bytes(data[at:at + 4], "big")
        if end > len(data):
            raise ValueError("damaged block")
        if name in PNG_DROP:
            dropped.append(name.decode())
        else:
            out += data[at:end]
        at = end
    return (bytes(out) if dropped else data), dropped


def main():
    check = "--check" in sys.argv[1:]
    found = failed = 0
    for path in sorted(p for f in FOLDERS for p in (ROOT / f).glob("*")):
        clean = {".webp": clean_webp, ".png": clean_png}.get(path.suffix.lower())
        if not clean:
            continue
        name = f"{path.parent.name}/{path.name}"
        try:
            data = path.read_bytes()
            new, dropped = clean(data)
            if not dropped:
                continue
            found += 1
            if not check:
                spare = path.with_name(path.name + ".tmp")
                spare.write_bytes(new)
                os.replace(spare, path)
            print(f"{name}: {', '.join(dropped)}, {len(data) - len(new)} bytes")
        except (OSError, ValueError) as error:
            failed += 1
            print(f"{name}: left as it was ({error})")
    print(f"{found} file(s) {'have hidden metadata' if check else 'cleaned'}, {failed} problem(s).")
    return 1 if failed or (check and found) else 0


if __name__ == "__main__":
    sys.exit(main())
