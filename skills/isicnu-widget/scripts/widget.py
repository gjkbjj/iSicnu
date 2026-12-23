#!/usr/bin/env python3
"""Create and check iSicnu .iswidget 2.0 themes using only Python 3.9+."""
import argparse
import json
import re
import struct
import zipfile
import zlib
from pathlib import Path

SIZES = ("WIDE", "SMALL", "LARGE")
STATES = "NEXT EARLY BUSY SOON RUSH CLASS ENDING BREAK DONE FRIDAY FREE UNKNOWN".split()
EMPTY = STATES[-4:]
IMAGE = r"img_[a-zA-Z0-9_-]{1,40}\.png"
MB = 1024 * 1024
PNG = b"\x89PNG\r\n\x1a\n"


def require(ok, what):
    if not ok:
        raise ValueError(what)


def length(text):
    return len(text.encode("utf-16-le")) // 2


def color(value):
    require(re.fullmatch("#?[0-9a-fA-F]{6}", value), "颜色应为 #RRGGBB")
    return int(value.lstrip("#"), 16) - 0x1000000


def sketch(bg, ink, accent):
    # Diagram only. Android redraws the preview using local course information.
    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data))

    def rgb(c):
        return (c & 0xffffff).to_bytes(3, "big")

    w, h = 360, 144
    rows = [bytearray(rgb(bg) * w) for _ in range(h)]
    for y, width, height, c in [(17, 78, 9, accent), (48, 184, 19, ink),
                                (88, 114, 11, accent), (115, 96, 9, ink)]:
        for row in rows[y:y+height]:
            start = 3 * ((w - width) // 2)
            row[start:start+3*width] = rgb(c) * width
    header = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
    data = zlib.compress(b"".join(b"\0" + r for r in rows))
    return PNG + chunk(b"IHDR", header) + chunk(b"IDAT", data) + chunk(b"IEND", b"")


def template(name, bg, ink, accent):
    files = {"manifest.json": dict(format="iswidget", version="2.0", name=name,
                                   sizes=["SMALL", "LARGE"])}
    for size, sizes in zip(SIZES, [(15, 29, 18, 15), (12, 20, 15, 13), (24, 42, 28, 23)]):
        tag, title, clock, room = sizes
        layers = []

        def add(field, y, px, paint, states, text=""):
            layers.append(dict(field=field, x=.5, y=y, size=px, color=paint, font="SANS",
                               bold=field != "ROOM", maxWidth=.9, states=states, text=text))

        add("TEXT", .15, tag, accent, STATES[:-4], "{星期} · {状态}")
        add("NAME", .40, title, ink, STATES[:-4])
        add("TIME", .65, clock, accent, STATES[:-4])
        add("ROOM", .84, room, ink, STATES[:-4])
        add("TEXT", .31, tag, accent, ["FREE"], "今天，慢一点")
        add("TEXT", .31, tag, accent, ["FRIDAY", "DONE"], "收工啦")
        add("TEXT", .31, tag, accent, ["UNKNOWN"], "课表状态")
        add("NAME", .59, title, ink, EMPTY)
        prefix = "" if size == "WIDE" else size + "_"
        files[prefix+"layout.json"] = dict(size=size, background=bg, elements=layers)
    return files


def check_png(data, limit):
    require(data.startswith(PNG) and data[12:16] == b"IHDR", "需要 PNG")
    w, h = struct.unpack(">II", data[16:24])
    require(0 < w <= limit and 0 < h <= limit, f"图片尺寸超过 {limit} 或无效")
    pos, tags = 8, []
    while pos < len(data):
        n = int.from_bytes(data[pos:pos+4], "big")
        block = data[pos+4:pos+8+n]
        crc = data[pos+8+n:pos+12+n]
        require(len(crc) == 4 and zlib.crc32(block) == int.from_bytes(crc, "big"), "PNG 校验失败")
        tags.append(block[:4])
        pos += n + 12
    require(b"IDAT" in tags and tags[-1] == b"IEND", "PNG 不完整")


def check(parts):
    require(sum(map(len, parts.values())) <= 9*MB, "建议将解压总量控制在 9 MiB 内")
    used = {"manifest.json", "preview.png"}

    def read(key, limit):
        used.add(key)
        data = parts[key]
        require(0 < len(data) <= limit, key + " 大小错误")
        return data

    def document(key, limit):
        raw = read(key, limit).decode("utf-8")
        # Match Android's nesting and unquoted character restrictions.
        depth = 0
        for char in re.sub(r'"(?:[^"\\]|\\.)*"', '""', raw):
            depth += int(char in "[{") - int(char in "]}")
            require(depth <= 5 and char not in "/#'", key + " JSON 格式异常")
        return json.loads(raw)

    m = document("manifest.json", 4096)
    require(m["format"] == "iswidget" and m["version"] == "2.0", "只校验 2.0")
    require(m["name"].strip() and length(m["name"]) <= 32 and
            not re.search(r"[\x00-\x1f\x7f-\x9f]", m["name"]), "名称无效")
    extra = m["sizes"]
    require(isinstance(extra, list) and len(set(extra)) == len(extra) <= 2 and
            set(extra) <= set(SIZES), "sizes 只能列出其他尺寸")
    check_png(read("preview.png", 3*MB), 1600)
    images = set()
    for variant in [""] + extra:
        prefix = variant + "_" if variant else ""
        layout = document(prefix+"layout.json", 256*1024)
        size = layout["size"]
        require(size in SIZES and (size == variant if variant else size not in extra), "尺寸不匹配")
        background = m.get(prefix+"background")
        if background:
            require("background" not in layout and background in
                    (prefix+"background.png", prefix+"background.jpg"), "背景配置冲突")
            data = read(background, 6*MB)
            if background.endswith(".png"):
                check_png(data, 1600)
            else:
                require(data.startswith(b"\xff\xd8"), "需要 JPEG")
        if "background" in layout:
            require(type(layout["background"]) is int and -2**31 <= layout["background"] < 2**31, "底色无效")
        layers = layout["elements"]
        require(isinstance(layers, list) and 1 <= len(layers) <= 64, "每个尺寸需要 1–64 层")
        for i, layer in enumerate(layers):
            label = f"{size} 第 {i+1} 层"
            require(layer["field"] in ("NAME", "TIME", "ROOM", "TEACHER", "TEXT", "IMAGE")
                    and layer["font"] in ("SYSTEM", "SANS", "SERIF", "MONO", "BRUSH", "FILE")
                    and type(layer["color"]) is int and -2**31 <= layer["color"] < 2**31, label)
            for key, low, high in (("x", 0, 1), ("y", 0, 1), ("size", 8, 80),
                                   ("angle", -180, 180), ("maxWidth", .05, 1)):
                v = layer.get(key, {"angle": 0, "maxWidth": 1}.get(key))
                require(type(v) in (int, float) and low <= v <= high, label + " " + key)
            states = layer.get("states", [])
            require(isinstance(states, list) and set(states) <= set(STATES), label + " states")
            require("replacements" not in layer, label + " 不能携带课程映射")
            for key, cap in (("text", 60), ("instruction", 300), ("fontName", 80), ("fontId", 64)):
                require(length(layer.get(key, "")) <= cap, label + " " + key)
            if layer["field"] == "IMAGE":
                image = layer["image"]
                require(re.fullmatch(IMAGE, image), label + " image")
                if image not in images:
                    check_png(read(image, MB), 480)
                    images.add(image)
            else:
                require(not layer.get("image"), label + " 非图片图层")
        for state in STATES:
            if not any(not e.get("states") or state in e["states"] for e in layers):
                print("提示", size, state, "没有可见图层")
    require(len(images) <= 32 and set(parts) == used, "图片超过 32 张或包含未引用条目")
    return m["name"]


def create(args):
    palette = [color(c) for c in (args.bg, args.ink, args.accent)]
    files = template(args.name, *palette)
    args.folder.mkdir(parents=True, exist_ok=False)
    for key, obj in files.items():
        (args.folder/key).write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")
    (args.folder/"preview.png").write_bytes(sketch(*palette))


def build(args):
    require(args.output.suffix == ".iswidget", "输出扩展名应为 .iswidget")
    parts = {}
    for path in args.folder.iterdir():
        require(path.is_file() and not path.is_symlink() and path.stat().st_size <= 6*MB,
                "只放入主题文件，移走目录、链接或超大文件")
        require(len(parts) < 40, "条目过多")
        parts[path.name] = path.read_bytes()
    name = check(parts)
    with zipfile.ZipFile(args.output, "x", zipfile.ZIP_DEFLATED) as archive:
        for key in sorted(parts):
            archive.writestr(key, parts[key])
    print("已生成", name, args.output)


def verify(args):
    require(args.file.stat().st_size <= 10*MB, "文件过大")
    with zipfile.ZipFile(args.file) as archive:
        entries = archive.infolist()
        require(len(set(archive.namelist())) == len(entries) <= 40 and
                sum(e.file_size for e in entries) <= 9*MB, "重复条目或包过大")
        require(all(e.compress_type in (0, 8) and not e.flag_bits & 1 for e in entries), "压缩方式不支持")
        print("结构检查通过", check({e.filename: archive.read(e) for e in entries}))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    commands = cli.add_subparsers(required=True)
    init = commands.add_parser("init")
    init.add_argument("folder", type=Path)
    init.add_argument("--name", default="晴空")
    init.add_argument("--bg", default="#EFF6FF")
    init.add_argument("--ink", default="#152F52")
    init.add_argument("--accent", default="#2259A6")
    init.set_defaults(run=create)
    pack = commands.add_parser("build")
    pack.add_argument("folder", type=Path)
    pack.add_argument("output", type=Path)
    pack.set_defaults(run=build)
    validate = commands.add_parser("check")
    validate.add_argument("file", type=Path)
    validate.set_defaults(run=verify)
    options = cli.parse_args()
    try:
        options.run(options)
    except (ValueError, KeyError, TypeError, AttributeError, OSError, RuntimeError,
            RecursionError, zipfile.BadZipFile, struct.error, zlib.error) as exc:
        cli.error(str(exc))
