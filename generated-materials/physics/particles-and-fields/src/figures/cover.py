"""Cover: a collision. Each particle leaves as a wave, and a magnet bends it.
More momentum means a straighter path (radius = p / qB) and a shorter wavelength (h / p), so one number draws both."""
from _c import *
from PIL import Image, ImageDraw, ImageChops, ImageFilter
W, H = 1700, 2190; CX, CY = 850, 800; TONES = [(255, 96, 84), (255, 186, 60), (56, 214, 180), (92, 146, 255), (178, 124, 255)]
rng = np.random.default_rng(11); img = Image.new("RGB", (W, H))
jets = rng.uniform(0, 2 * np.pi, 5)
for i in range(64):
    p = 10**rng.uniform(-.55, .75); a = rng.choice(jets) + rng.normal(0, .23) if i % 3 else rng.uniform(0, 2 * np.pi); q = rng.choice([-1, 1]); R = 640 * p; lam = 34 / p**.7      # the exponent keeps the slow waves on the page
    s = np.arange(0, min(1500, 1.86 * np.pi * R), 1.2); th = a + q * s / R; x = CX + q * R * (np.sin(th) - np.sin(a)); y = CY - q * R * (np.cos(a) - np.cos(th))
    amp = np.clip(s / 160, 0, 1) * min(15, lam * .3); w = amp * np.sin(2 * np.pi * s / lam); X, Y = x + w * np.sin(th), y + w * np.cos(th); fade = np.exp(-(s / 900)**2.2); c = TONES[i % 5]
    layer = Image.new("RGB", (W, H)); d = ImageDraw.Draw(layer)
    for k in range(0, len(s) - 9, 8): d.line(list(zip(X[k:k + 10], Y[k:k + 10])), fill=tuple(int(v * fade[k]) for v in c), width=4)
    img = ImageChops.add(img, layer)
core = Image.new("RGB", (W, H)); ImageDraw.Draw(core).ellipse([CX - 13, CY - 13, CX + 13, CY + 13], fill=(255, 250, 235)); img = ImageChops.add(img, core); small = img.resize((W // 4, H // 4), Image.BOX)
for r, g in ((3, .7), (11, .7), (34, .8)): b = small.filter(ImageFilter.GaussianBlur(r)).point(lambda v, g=g: min(255, int(v * g))); img = ImageChops.add(img, b.resize((W, H), Image.BICUBIC))
img.save(f"{SRC}/cover.jpg", quality=86)
