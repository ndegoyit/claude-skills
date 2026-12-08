"""Cut a product/person photo out of a plain studio background.

Usage: python3 -I remove_background.py SRC DST THRESHOLD [holes] [cut_fraction]
  THRESHOLD     colour distance from the border colour counted as background (try 28-45)
  holes         any value: also clear large enclosed background areas (e.g. inside a tote handle)
  cut_fraction  0-1: rows below this fraction of the height stay fully opaque (protects shadows/feet)
  env CLOSE=n   run an n-pixel mask closing pass to fill pinholes
Output: RGBA PNG with a feathered edge and a soft contact shadow kept from the original.
"""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
src, dst, T = sys.argv[1], sys.argv[2], float(sys.argv[3])
im = np.asarray(Image.open(src).convert('RGB')).astype(np.float32)
h, w, _ = im.shape
b = np.concatenate([im[:6].reshape(-1,3), im[-6:].reshape(-1,3), im[:, :6].reshape(-1,3), im[:, -6:].reshape(-1,3)])
bg = np.median(b, 0)
dist = np.sqrt(((im - bg) ** 2).sum(-1))
cand = dist < T
lab, n = nd.label(cand)
border = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
border = border[border > 0]
region = np.isin(lab, border)
if len(sys.argv)>4:
    sizes=nd.sum(cand,lab,range(1,n+1)); big=[i+1 for i,v in enumerate(sizes) if v>0.002*h*w]
    region |= np.isin(lab,big)
cut=float(sys.argv[5]) if len(sys.argv)>5 else 1.0
region[int(cut*h):]=False
fg = (~region).astype(np.float32)
fg = nd.binary_opening(fg > 0.5, iterations=2)
import os
ci=int(os.environ.get("CLOSE","0"))
if ci: fg = nd.binary_closing(np.pad(fg,ci,mode="edge"), iterations=ci)[ci:-ci,ci:-ci]
fg = fg.astype(np.float32)
fg = nd.gaussian_filter(fg, 1.2)
L = im @ np.array([.299, .587, .114]); Lbg = bg @ np.array([.299, .587, .114])
sh = np.clip((Lbg - L) / max(Lbg, 1) * 1.8, 0, 0.55) * region
a = np.maximum(fg, sh)
rgb = np.where(fg[..., None] > 0.02, im, 0)
out = np.dstack([rgb, a * 255]).clip(0, 255).astype(np.uint8)
Image.fromarray(out, 'RGBA').save(dst)
print(dst, 'bg', '#%02x%02x%02x' % tuple(bg.astype(int)))
