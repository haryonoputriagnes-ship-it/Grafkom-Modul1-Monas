from PIL import Image
import glob, os, csv

rows = []
for i, f in enumerate(sorted(glob.glob("foto_monas/*.jpg"))):
    im = Image.open(f)
    w, h = im.size
    exif = im.getexif()
    model = exif.get(272, "")
    iso = exif.get(34855, "")
    out = f"data/monas_{i:02d}.ppm"
    im.convert("RGB").save(out)
    note = f"Monas foto {i+1}"
    if model:
        note += f", {model}"
    if iso:
        note += f", ISO {iso}"
    rows.append((os.path.basename(out), w, h, os.path.getsize(out), "PPM/P6", note))

with open("data/manifest.csv", "w", newline="") as fh:
    wr = csv.writer(fh)
    wr.writerow(["filename", "width", "height", "on_disk_bytes", "format", "note"])
    wr.writerows(rows)
print("wrote", len(rows), "images + manifest.csv")