from PIL import Image, ImageDraw


def make_icon(out_path="app.ico", size=512):
    grad = Image.new("RGB", (size, size))
    px = grad.load()
    for y in range(size):
        for x in range(size):
            t = (x + y) / (2 * size)
            px[x, y] = (
                int(79 + (6 - 79) * t),
                int(70 + (182 - 70) * t),
                int(229 + (212 - 229) * t),
            )

    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        [0, 0, size - 1, size - 1], radius=int(size * 0.22), fill=255
    )
    icon = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    icon.paste(grad, (0, 0), mask)

    hl = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    ImageDraw.Draw(hl).ellipse(
        [-size * 0.3, -size * 0.7, size * 1.3, size * 0.3],
        fill=(255, 255, 255, 60),
    )
    icon = Image.alpha_composite(icon, hl)

    d = ImageDraw.Draw(icon)
    cx, cy = size // 2, int(size * 0.56)
    cloud = (255, 255, 255, 250)
    d.ellipse([cx - size * 0.20, cy - size * 0.18, cx + size * 0.20, cy + size * 0.22], fill=cloud)
    d.ellipse([cx - size * 0.30, cy - size * 0.06, cx - size * 0.02, cy + size * 0.22], fill=cloud)
    d.ellipse([cx + size * 0.02, cy - size * 0.08, cx + size * 0.30, cy + size * 0.22], fill=cloud)
    d.rectangle([cx - size * 0.22, cy + size * 0.10, cx + size * 0.22, cy + size * 0.22], fill=cloud)

    arrow = (79, 70, 229, 255)
    ax, ay = cx, cy + int(size * 0.02)
    aw, ah = int(size * 0.055), int(size * 0.14)
    d.polygon([(ax, ay - ah * 0.55), (ax - aw, ay + ah * 0.05), (ax + aw, ay + ah * 0.05)], fill=arrow)
    d.rectangle([ax - aw * 0.4, ay + ah * 0.05, ax + aw * 0.4, ay + ah * 0.55], fill=arrow)

    icon.save(
        out_path,
        format="ICO",
        sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)],
    )
    print("已生成", out_path)


if __name__ == "__main__":
    make_icon()