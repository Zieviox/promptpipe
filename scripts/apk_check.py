#!/usr/bin/env python3
"""Why won't an APK install? Checks what Android's installer checks before it says "package
appears to be invalid": the zip, the manifest (package, version code, SDK levels), resources.arsc
stored and aligned, the native libraries, the signature blocks. With a second APK (one that
installs), prints both side by side. Usage: python3 apk_check.py new.apk [old.apk]"""
import struct, sys, zipfile

ATTRS = {0x0101021B: "versionCode", 0x0101021C: "versionName", 0x0101020C: "minSdk",
         0x01010270: "targetSdk", 0x010104EA: "extractNativeLibs"}


def strings_read(data, at):
    count, _, flags, start = struct.unpack_from("<IIII", data, at + 8)
    utf8 = flags & 0x100
    out = []
    for i in range(count):
        p = at + start + struct.unpack_from("<I", data, at + 28 + 4 * i)[0]
        if utf8:
            p += 2 if data[p] & 0x80 else 1
            n = data[p] & 0x7F
            if data[p] & 0x80:
                n = (n << 8) | data[p + 1]
                p += 1
            out.append(data[p + 1:p + 1 + n].decode("utf-8", "replace"))
        else:
            n = struct.unpack_from("<H", data, p)[0]
            out.append(data[p + 2:p + 2 + 2 * n].decode("utf-16le", "replace"))
    return out


def manifest_read(data):
    """The package and the attributes in ATTRS from the binary AndroidManifest.xml."""
    found, strings, ids, at = {}, [], [], 8
    while at < len(data):
        kind, _, size = struct.unpack_from("<HHI", data, at)
        if kind == 0x0001:
            strings = strings_read(data, at)
        elif kind == 0x0180:
            ids = list(struct.unpack_from(f"<{(size - 8) // 4}I", data, at + 8))
        elif kind == 0x0102:
            found.update(element_read(data, at, strings, ids))
        at += size
    return found


def element_read(data, at, strings, ids):
    found = {}
    name = strings[struct.unpack_from("<I", data, at + 20)[0]]
    first, _, count = struct.unpack_from("<HHH", data, at + 24)
    for i in range(count):
        a = at + 16 + first + 20 * i
        key, raw, kind, value = struct.unpack_from("<4xIIxxxBI", data, a)
        label = ATTRS.get(ids[key] if key < len(ids) else 0)
        if name == "manifest" and strings[key] == "package":
            found["package"] = strings[raw]
        if label and label not in found:
            found[label] = strings[raw] if kind == 0x03 else value
    return found


def data_offset(path, info):
    with open(path, "rb") as f:
        f.seek(info.header_offset)
        head = f.read(30)
    name_len, extra_len = struct.unpack_from("<HH", head, 26)
    return info.header_offset + 30 + name_len + extra_len


def apk_check(path):
    report, problems = {}, []
    try:
        z = zipfile.ZipFile(path)
    except Exception as e:
        return {"zip": f"NOT A ZIP: {e}"}, ["the file isn't a whole APK (copy cut short?)"]
    bad = z.testzip()
    report["zip"] = "ok" if not bad else f"BROKEN at {bad}"
    if bad:
        problems.append(f"broken zip entry {bad}")
    names = z.namelist()
    if len(names) != len(set(names)):
        problems.append("duplicate entries in the zip")
    if "AndroidManifest.xml" not in names:
        return report, problems + ["no AndroidManifest.xml"]
    report.update(manifest_read(z.read("AndroidManifest.xml")))
    arsc = z.getinfo("resources.arsc") if "resources.arsc" in names else None
    if arsc:
        stored = arsc.compress_type == zipfile.ZIP_STORED
        aligned = data_offset(path, arsc) % 4 == 0
        report["resources.arsc"] = f"{'stored' if stored else 'COMPRESSED'}, {'aligned' if aligned else 'NOT ALIGNED'}"
        if not (stored and aligned):
            problems.append("resources.arsc must be stored and 4-byte aligned (targetSdk 30+)")
    libs = [i for i in z.infolist() if i.filename.startswith("lib/")]
    report["abis"] = sorted({i.filename.split("/")[1] for i in libs})
    report["libs"] = f"{len(libs)}, {sum(i.compress_type == zipfile.ZIP_STORED for i in libs)} stored"
    for i in libs:
        if i.compress_type == zipfile.ZIP_STORED and data_offset(path, i) % 4096:
            problems.append(f"{i.filename} stored but not page aligned")
    with open(path, "rb") as f:
        f.seek(0, 2)
        f.seek(max(0, f.tell() - 4 * 1024 * 1024))
        tail = f.read()
    report["v1 signature"] = any(n.startswith("META-INF/") and n.endswith((".RSA", ".EC", ".DSA")) for n in names)
    report["v2+ signature block"] = b"APK Sig Block 42" in tail or "see apksigner"
    return report, problems


def main():
    results = [(p, *apk_check(p)) for p in sys.argv[1:]]
    keys = sorted({k for _, r, _ in results for k in r})
    for k in keys:
        print(f"{k:22} " + " | ".join(str(r.get(k, "-")) for _, r, _ in results))
    for path, _, problems in results:
        print(f"\n{path}: " + ("; ".join(problems) if problems else "nothing wrong found"))


if __name__ == "__main__":
    main()
