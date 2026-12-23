import base64
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    parts = []
    i = 0
    while os.path.exists(os.path.join(HERE, f"data{i}.txt")):
        with open(os.path.join(HERE, f"data{i}.txt")) as f:
            parts.append(f.read().strip())
        i += 1
    assert parts, "no image data files found"
    image = base64.b64decode("".join(parts))
    assert image[:2] == b"\xff\xd8", "image is not JPEG"
    assert image[-2:] == b"\xff\xd9", "image truncated: no JPEG end-of-image marker"
    assert len(image) >= 10240, f"image suspiciously small: {len(image)} bytes"
    # SOI/EOI framing plus the size floor catch truncated or corrupted
    # base64 payloads before anything is written to the output dir.
    print(f"decoded image: {len(image)} bytes, JPEG framing OK")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as f:
        f.write(image)
    with open(path, "rb") as f:
        assert f.read() == image, "written image does not match source"
    written_size = os.path.getsize(path)
    assert written_size == len(image), (
        f"written size {written_size} != decoded size {len(image)}"
    )
    print(f"wrote {path}: {written_size} bytes verified")


if __name__ == "__main__":
    main()
