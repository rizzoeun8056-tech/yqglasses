"""Export the care guide's original diagrams and selected photos as WebP."""

from io import BytesIO
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "public/images/blog/cake-knife-care"
PAPER, CARD, BORDER = "#f2ebe2", "#fffcf8", "#e0d3c5"
INK, MUTED, COPPER = "#302622", "#61554c", "#995238"
STEEL, EDGE, WOOD, WATER = "#dce6e8", "#647980", "#dcb598", "#83aeb9"


def font(size, bold=False):
    names = ("Arial Bold.ttf", "DejaVuSans-Bold.ttf") if bold else ("Arial.ttf", "DejaVuSans.ttf")
    for name in names:
        for path in (Path("/System/Library/Fonts/Supplemental") / name, name):
            try:
                return ImageFont.truetype(str(path), size)
            except OSError:
                continue
    return ImageFont.load_default(size=size)


class Drawing:
    """Place an icon in its own 100 by 88 pixel coordinate space."""

    def __init__(self, draw, x, y):
        self.draw, self.x, self.y = draw, x, y

    def points(self, points):
        return [(self.x + x, self.y + y) for x, y in points]

    def box(self, box):
        x1, y1, x2, y2 = box
        return self.x + x1, self.y + y1, self.x + x2, self.y + y2

    def line(self, points, color=INK, width=2):
        self.draw.line(self.points(points), fill=color, width=width, joint="curve")

    def rect(self, box, color, edge=INK, radius=5):
        self.draw.rounded_rectangle(self.box(box), radius=radius, fill=color, outline=edge, width=2)

    def oval(self, box, color, edge=None):
        self.draw.ellipse(self.box(box), fill=color, outline=edge, width=2)

    def poly(self, points, color, edge=INK):
        self.draw.polygon(self.points(points), fill=color, outline=edge, width=2)

    def text(self, x, y, words, size=13):
        self.draw.text((self.x + x, self.y + y), words, fill=INK, font=font(size, True), anchor="mm")

    def drop(self, x, y, color=WATER):
        self.poly([(x, y), (x - 6, y + 9), (x - 6, y + 13), (x, y + 17),
                   (x + 6, y + 13), (x + 6, y + 9)], color, EDGE)

    def blade(self, y=36):
        self.poly([(20, y), (88, y - 7), (88, y + 6), (77, y + 20),
                   (26, y + 20), (20, y + 14)], STEEL, EDGE)

    def handle(self, wood=False):
        color = WOOD if wood else STEEL
        self.rect((13, 34, 47, 52), STEEL, EDGE)
        self.rect((45, 25, 91, 61), color, COPPER if wood else EDGE, 12)
        if wood:
            for y in (34, 43, 52):
                self.line([(58, y + 3), (69, y), (82, y + 2)], COPPER, 1)
        else:
            for x, y in ((57, 35), (69, 49), (77, 37), (82, 47), (61, 50)):
                self.oval((x - 2, y - 2, x + 2, y + 2), EDGE)

    def cloth(self, y=39):
        self.poly([(22, y), (70, y - 3), (80, y + 24), (28, y + 26)], "#e7c4af", COPPER)
        self.line([(31, y + 6), (66, y + 4), (73, y + 19)], COPPER, 1)

    def case(self, open_case=False):
        if open_case:
            self.rect((8, 14, 92, 44), WOOD, COPPER)
        self.rect((8, 35, 92, 72), WOOD, COPPER)
        if open_case:
            self.rect((15, 41, 85, 65), "#604b42", COPPER)
            self.rect((23, 46, 76, 51), STEEL, None, 2)
            self.rect((28, 55, 76, 60), STEEL, None, 2)
        else:
            self.line([(9, 48), (91, 48)], COPPER)
            self.rect((45, 44, 55, 54), CARD, COPPER, 2)


def draw_icon(d, name):
    if name in ("blade", "mirror", "brushed", "proof", "engraving"):
        d.blade()
        if name == "mirror":
            d.poly([(42, 34), (54, 33), (36, 54), (27, 54)], CARD, None)
            d.line([(59, 48), (67, 40), (72, 43)], EDGE, 1)
        elif name == "brushed":
            for y in (40, 44, 48, 52):
                d.line([(28, y), (78, y)], EDGE, 1)
        elif name in ("proof", "engraving"):
            d.text(55, 46, "A & B")
            if name == "proof":
                d.oval((70, 48, 92, 70), CARD, COPPER)
                d.line([(88, 66), (95, 74)], COPPER, 3)
            else:
                d.drop(63, 11)
                d.line([(22, 65), (73, 65), (80, 61)], COPPER)
    elif name in ("silver", "tarnish"):
        d.rect((16, 45, 84, 64), WOOD, COPPER, 4)
        d.rect((16, 36, 84, 45), STEEL, EDGE, 3)
        if name == "tarnish":
            for x in (31, 46, 57, 70):
                d.oval((x - 3, 28, x + 3, 34), "#635b60")
        else:
            d.line([(58, 17), (58, 30)], EDGE, 1)
            d.line([(51, 24), (65, 24)], EDGE, 1)
    elif name in ("wood", "acrylic"):
        d.handle(wood=name == "wood")
    elif name == "wash":
        d.line([(23, 41), (23, 22), (35, 15), (57, 15), (64, 21), (64, 28)], EDGE, 4)
        d.line([(14, 43), (33, 43)], EDGE, 4)
        d.drop(64, 35)
        d.blade(60)
    elif name == "dry":
        d.cloth(38)
        d.line([(70, 14), (70, 30)], EDGE)
        d.line([(62, 22), (78, 22)], EDGE)
    elif name == "polish":
        d.blade(47)
        d.cloth(31)
        d.line([(25, 20), (67, 20), (61, 15)], COPPER)
    elif name in ("case", "slots", "strip"):
        d.case(open_case=name != "case")
        if name == "strip":
            d.rect((31, 21, 70, 32), "#ecc98d", COPPER, 2)
            d.line([(38, 26), (64, 26)], COPPER, 1)
    elif name == "solvents":
        d.rect((38, 16, 62, 31), STEEL, EDGE)
        d.rect((28, 29, 72, 71), "#f1dccd", COPPER, 10)
        d.drop(50, 40)
        d.line([(22, 74), (80, 17)], COPPER, 3)
    elif name == "heat":
        d.rect((44, 13, 56, 60), CARD, COPPER)
        d.oval((38, 55, 62, 78), "#e2a38a", COPPER)
        d.line([(50, 34), (50, 67)], COPPER, 3)
        for y in (26, 36, 46):
            d.line([(63, y), (74, y)], EDGE)
    elif name == "impact":
        d.poly([(26, 16), (42, 11), (62, 54), (46, 60)], STEEL, EDGE)
        d.line([(28, 39), (32, 56)], COPPER)
        d.line([(18, 74), (35, 74), (41, 65), (48, 75), (53, 64),
                (60, 74), (82, 74)], COPPER)


DIAGRAMS = {
    "materials": [
        ("blade", "Stainless steel", "Blade and server"),
        ("silver", "Silver plate", "Surface finish"),
        ("wood", "Wood", "Handle and joint"),
        ("acrylic", "Acrylic", "Solid or hollow"),
    ],
    "wedding-cleanup": [
        ("wash", "Hand-wash", "Lukewarm water"),
        ("dry", "Dry promptly", "Soft cloth"),
        ("slots", "Set aside", "Separate both pieces"),
    ],
    "stainless-finishes": [
        ("mirror", "Mirror polish", "Fine marks are easier to see"),
        ("brushed", "Brushed finish", "Wipe along the grain"),
    ],
    "silver-plate": [
        ("tarnish", "Tarnish", "Dark surface layer"),
        ("polish", "Polish lightly", "Only as needed"),
        ("strip", "Protect in storage", "Anti-tarnish strip"),
    ],
    "acrylic-handle": [
        ("solvents", "Avoid solvents", "Risk of fine cracks"),
        ("heat", "Avoid high heat", "Risk of warping"),
        ("impact", "Prevent drops", "Risk of chips"),
    ],
    "engraving": [
        ("proof", "Approve a sample", "Review the mark on the actual finish"),
        ("engraving", "Dry the engraving", "Use a soft cloth"),
    ],
    "storage": [
        ("dry", "Dry fully", "Before closing the lid"),
        ("slots", "Use fitted slots", "Keep both pieces apart"),
        ("case", "Store in a dry cabinet", "Away from direct sun"),
    ],
}


def export_webp(image, name):
    for quality in range(94, 39, -1):
        buffer = BytesIO()
        image.save(buffer, "WEBP", quality=quality, method=6)
        if buffer.tell() < 30_000:
            (OUTPUT / f"{name}.webp").write_bytes(buffer.getvalue())
            print(f"{name}: {image.width} x {image.height}, {buffer.tell()} bytes")
            return
    raise ValueError(f"Unable to export {name} under 30,000 bytes.")


def make_diagram(cards):
    width, height = 600, 220
    image = Image.new("RGB", (width, height), PAPER)
    draw = ImageDraw.Draw(image)
    margin, gap = 14, 10
    card_width = (width - 2 * margin - gap * (len(cards) - 1)) / len(cards)
    label_size = 16 if len(cards) == 4 else 17
    for index, (icon, title, note) in enumerate(cards):
        left = round(margin + index * (card_width + gap))
        right = round(left + card_width)
        center = (left + right) // 2
        draw.rounded_rectangle((left, 20, right, 200), radius=12, fill=CARD, outline=BORDER)
        draw.line((center - 14, 133, center + 14, 133), fill=COPPER, width=2)
        draw_icon(Drawing(draw, center - 50, 33), icon)
        draw.text((center, 154), title, font=font(label_size, True), fill=INK, anchor="mm")
        draw.text((center, 177), note, font=font(13), fill=MUTED, anchor="mm")
    return image


def export_square_photo(name, source):
    with Image.open(ROOT / source) as original:
        photo = ImageOps.exif_transpose(original).convert("RGB")
        photo = ImageOps.fit(photo, (600, 600), Image.Resampling.LANCZOS)
        export_webp(photo, name)


if __name__ == "__main__":
    OUTPUT.mkdir(parents=True, exist_ok=True)
    for name, cards in DIAGRAMS.items():
        export_webp(make_diagram(cards), name)
    export_square_photo(
        "rhinestone-filled-cake-serving-set",
        "knowledge-base/assets/cake-knife-server/oh42053/oh42053-clear-filled-handle-pair.webp",
    )
    export_square_photo("acrylic-set", "design/blog/source-images/acrylic-set-original.png")
