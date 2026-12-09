"""Create optimized 600x400 WebP images for the wedding keepsake article."""
from pathlib import Path
import io
import sys

from PIL import Image, ImageEnhance, ImageOps

ROOT = Path(__file__).resolve().parents[1]
OUTPUTS = {
    "wedding-cake-knife-server-hero.webp": "public/images/cake-knife-sets/rose-pair.webp",
    # Yaren Kılıç, https://www.pexels.com/photo/23224792/
    "couple-cutting-wedding-cake.webp": "design/blog/source-images/wedding-cake-cutting-pexels-23224792.jpg",
    "wedding-cake-knife-engraving.webp": "public/images/cake-knife-sets/rose-jack-engraved-set.webp",
    "wedding-cake-knife-decorative-set.webp": "public/images/blog/cake-serving-set-studded-handles.webp",
    "wedding-cake-knife-server-wooden-box.webp": "knowledge-base/assets/cake-knife-server/studded-handle/studded-handle-knife-server-wood-box.webp",
    "wedding-cake-knife-gift-box.webp": "public/images/blog/cake-knife-server-foam-box.webp",
}

for filename in sys.argv[1:] or OUTPUTS:
    source = ROOT / OUTPUTS[filename]
    # Keep the hands, knife and top of the cake in frame when cropping the portrait.
    centering = (0.5, 0.62) if filename == "couple-cutting-wedding-cake.webp" else (0.5, 0.48)
    with Image.open(source) as image:
        image = ImageOps.exif_transpose(image).convert("RGB")
        image = ImageOps.fit(image, (600, 400), centering=centering, method=Image.Resampling.LANCZOS)
        image = ImageEnhance.Color(image).enhance(1.04)
        image = ImageEnhance.Contrast(image).enhance(1.03)
        image = ImageEnhance.Sharpness(image).enhance(1.08)

        for quality in range(92, 49, -1):
            buffer = io.BytesIO()
            image.save(buffer, "WEBP", quality=quality, method=6)
            if len(buffer.getvalue()) < 30000:
                break
        else:
            raise RuntimeError(f"Could not compress {filename} below 30,000 bytes")

        destination = ROOT / "public/images/blog/wedding-meaning" / filename
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(buffer.getvalue())
        print(f"{destination.relative_to(ROOT)}: 600x400, {len(buffer.getvalue())} bytes, quality {quality}")
