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
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as f:
        f.write(image)
    with open(path, "rb") as f:
        assert f.read() == image, "written image does not match source"


if __name__ == "__main__":
    main()
