import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    assert os.path.getsize(src) <= 1048576
    with open(src, "rb") as f:
        assert f.read(8) == b"\x89PNG\r\n\x1a\n"
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")


if __name__ == "__main__":
    main()
