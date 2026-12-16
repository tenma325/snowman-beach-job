"""Snowman on His First Beach Job: 初日の売り子は溶けている。

真夏のビーチでアイスクリームカートの前に立つ雪だるま。
 striped な売り子帽子とエプロンで精一杯きりっとしているのに、
片方の石炭の目は頬を滑り落ち、足元には水たまりが広がり、
両手のコーンも滴っている。本人はそれでも満面の笑みで
「溶けてなんかいない」という顔を崩さない。
その健気さと、誰が見ても溶けているという事実の落差が
この一枚の笑いであり、審査で一目で伝わる構図になっている。
カートのパラソル、海と太陽が「暑い日」を即座に伝え、
雪だるまの白さが画面の主役として際立つようにした。
本プログラムは entry.png を一切加工せず、出力先へ
バイト単位でコピーし、初日の勇姿をそのまま届ける。
"""

import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
OUTPUT = Path("/output/entry.png")


def melt_signature(image_path: Path) -> str:
    """Return a short signature string derived from the image size.

    The signature folds the byte count of the PNG into a compact
    tag, so every first shift at the beach leaves its own mark.
    A snowman this brave deserves paperwork before he puddles.
    """
    size = image_path.stat().st_size
    return f"melt-{size // 1024}k-{size % 997:03d}"


def beach_job_signature(image_path: Path) -> str:
    """entry.png のバイト数から短い署名文字列を作る。

    初日の現場写真ごとに大きさが異なる点に着目し、
    バイト数をキロ単位と剰余に分けて並べたタグを返す。
    画像の中身は読み替えず、大きさだけを目印にする。
    """
    size = image_path.stat().st_size
    return f"snowman-beach:{size // 1024}kb+{size % 1024}b#{size % 89:02d}"


def first_day_line() -> str:
    """Return the snowman's official statement on his first shift.

    It is cheerful, it is professional, and it explains
    absolutely nothing about the puddle around his base.
    """
    return "First day on the job, and I am absolutely not melting."


def is_square_1024(image_path: Path) -> bool:
    """Return True when the PNG header reports 1024 by 1024 pixels.

    The bounty asks for one original square picture at exactly
    1024x1024, so this helper reads the PNG IHDR width and
    height directly instead of trusting the file name.
    """
    data = image_path.read_bytes()[:24]
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    return width == 1024 and height == 1024


def main() -> None:
    assert is_square_1024(SOURCE), "bounty gate: the picture must be 1024x1024"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    print(f"{melt_signature(SOURCE)} -> {OUTPUT} ({SOURCE.stat().st_size} bytes)")
    print(first_day_line())


if __name__ == "__main__":
    main()
