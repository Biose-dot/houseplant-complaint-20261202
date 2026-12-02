import os

# Pemenang turnamen internal (94 karakter, 18 kata, gate 1-140, maks 20 kata):
# detail konkret (pot retak, daun menyerah) + adegan tamu yang memalukan
# + twist tuduhan "low maintenance" — tanaman yang protes karena
# pemiliknya berbohong di depan tamu.
TEXT = "Day seven: my pot cracked, my leaves gave up, and you just told a guest I'm 'low maintenance.'"


def main():
    # Penulisan entry.txt: direktori diambil dari MAKEFUN_OUTPUT_DIR
    # (default "/output"); gate bounty 1-140 karakter dan maks 20 kata —
    # TEXT 94 karakter / 18 kata, jadi lolos tanpa pemotongan.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
