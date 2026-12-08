"""Turn a folder of slide/page PNGs into per-page PDFs, a full-quality merged PDF,
and (if needed) a lighter merged PDF that fits the Drive connector's upload limit.

Usage: python3 build_pdfs.py PNG_DIR OUT_DIR MERGED_NAME [--dpi 288] [--light-max-mb 7]

  PNG_DIR      PNGs named so that alphabetical order is page order (e.g. Brand_Guidelines_01_Cover.png)
  OUT_DIR      gets PDF-Pages/, PDF-Merged/<MERGED_NAME>.pdf and, if the full file is too big,
               PDF-Merged-Light/<MERGED_NAME>.pdf
  --dpi        resolution stamped into the PDF. 288 for 2x renders of 1920x1080 slides -> 13.33x7.5 in.
  --light-max-mb  target size for the light version (the Drive connector takes ~7.5 MB per call).

Prints every output file with its size and sha256 so uploads can use "sha256:<hex>:<path>".
"""
import argparse, glob, hashlib, os
from PIL import Image

ap = argparse.ArgumentParser()
ap.add_argument('png_dir'); ap.add_argument('out_dir'); ap.add_argument('merged_name')
ap.add_argument('--dpi', type=float, default=288)
ap.add_argument('--light-max-mb', type=float, default=7.0)
a = ap.parse_args()

files = sorted(glob.glob(os.path.join(a.png_dir, '*.png')))
assert files, 'no PNGs found'
pages = os.path.join(a.out_dir, 'PDF-Pages'); merged = os.path.join(a.out_dir, 'PDF-Merged')
os.makedirs(pages, exist_ok=True); os.makedirs(merged, exist_ok=True)

def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()

def report(p):
    print(f'{os.path.getsize(p)/1e6:6.2f} MB  {sha(p)}  {p}')

ims = []
for f in files:
    im = Image.open(f).convert('RGB'); ims.append(im)
    out = os.path.join(pages, os.path.splitext(os.path.basename(f))[0] + '.pdf')
    im.save(out, resolution=a.dpi, quality=95); report(out)

full = os.path.join(merged, a.merged_name + '.pdf')
ims[0].save(full, save_all=True, append_images=ims[1:], resolution=a.dpi, quality=92)
report(full)

if os.path.getsize(full) > a.light_max_mb * 1e6:
    light_dir = os.path.join(a.out_dir, 'PDF-Merged-Light'); os.makedirs(light_dir, exist_ok=True)
    light = os.path.join(light_dir, a.merged_name + '.pdf')
    for scale in (0.75, 0.6, 0.5, 0.4):
        small = [im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS) for im in ims]
        small[0].save(light, save_all=True, append_images=small[1:], resolution=a.dpi * scale, quality=88)
        if os.path.getsize(light) <= a.light_max_mb * 1e6:
            break
    print(f'light version at {scale:.0%} scale ({small[0].width}x{small[0].height}):')
    report(light)
