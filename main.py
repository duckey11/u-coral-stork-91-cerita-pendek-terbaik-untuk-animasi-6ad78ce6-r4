# makefun anchor 31c659a634b90bb893cd945384f28b03c3787ec1 round 34561000
"""Cerita pendek untuk animasi AI: Sinta dan layang-layang terakhir Mbah Wiji.

Menulis satu cerita pendek Bahasa Indonesia ke /output/entry.txt.
Stdlib saja, deterministik, tanpa waktu atau acakan.
"""

import os

STORY = (
    "Senja merayap di lapangan desa ketika Sinta, sepuluh tahun, duduk bersila "
    "di samping Mbah Wiji. Di antara mereka terhampar bambu tipis, kertas warna, "
    "dan benang. Tangan kakek yang dulu cekatan kini gemetar mengikat simpul, "
    "dan kakinya tak lagi sanggup berlari mengejar angin.\n"
    "\n"
    "Layangan-layangan mereka selalu jatuh, menukik ke sawah atau tersangkut "
    "di atap. Warga tertawa, tapi Sinta hanya memungut potongan bambu dan "
    "mulai lagi.\n"
    "\n"
    "Diam-diam, Sinta menempelkan surat kecil di ekor layangan terakhir. "
    "Surat untuk ibu yang bekerja jauh, yang tak pernah ia kirim.\n"
    "\n"
    "Keesokan senja, angin naik dari laut. Sinta berlari kecil, benang "
    "bergetar di tangannya, dan layangan itu melambung, makin tinggi sampai "
    "menjadi titik warna di langit jingga.\n"
    "\n"
    "Tiba-tiba benang putus. Sinta terdiam, lalu melambai. Layangan itu "
    "melayang bebas ke arah laut, tak jatuh, tak hilang. Semalaman ia menginap "
    "di langit, bintang kertas kecil di atas atap-atap desa. Mbah Wiji "
    "tersenyum. Akhirnya, ada layangan mereka yang terbang."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    data = STORY.encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, data)
    finally:
        os.close(fd)


if __name__ == "__main__":
    main()
