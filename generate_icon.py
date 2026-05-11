"""Generate icon.ico — a rounded-square gradient with two stacked PDF pages."""

from PIL import Image, ImageDraw, ImageFilter


def draw_gradient(size, top_color, bottom_color):
    image = Image.new("RGB", (size, size), top_color)
    draw = ImageDraw.Draw(image)
    for y in range(size):
        ratio = y / max(size - 1, 1)
        red = int(top_color[0] * (1 - ratio) + bottom_color[0] * ratio)
        green = int(top_color[1] * (1 - ratio) + bottom_color[1] * ratio)
        blue = int(top_color[2] * (1 - ratio) + bottom_color[2] * ratio)
        draw.line([(0, y), (size, y)], fill=(red, green, blue))
    return image


def draw_rounded_mask(size, radius, margin):
    mask = Image.new("L", (size, size), 0)
    draw = ImageDraw.Draw(mask)
    draw.rounded_rectangle(
        [margin, margin, size - margin, size - margin],
        radius=radius, fill=255,
    )
    return mask


def draw_page(canvas, box, fill, corner_size, shadow_offset):
    left, top, right, bottom = box
    shadow_box = [left + shadow_offset, top + shadow_offset,
                  right + shadow_offset, bottom + shadow_offset]
    shadow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    shadow_draw = ImageDraw.Draw(shadow)
    shadow_draw.rounded_rectangle(shadow_box, radius=12, fill=(0, 0, 0, 70))
    shadow = shadow.filter(ImageFilter.GaussianBlur(6))
    canvas.alpha_composite(shadow)

    draw = ImageDraw.Draw(canvas)
    draw.rounded_rectangle(box, radius=12, fill=fill)
    # Folded top-right corner triangle.
    fold_color = tuple(max(0, c - 30) for c in fill[:3]) + (255,)
    triangle = [
        (right - corner_size, top),
        (right, top + corner_size),
        (right - corner_size, top + corner_size),
    ]
    draw.polygon(triangle, fill=fold_color)
    # Text lines on the page.
    line_color = (200, 210, 230, 255)
    line_x_start = left + 14
    line_x_end = right - 18
    line_y = top + corner_size + 16
    for _index in range(4):
        draw.rounded_rectangle(
            [line_x_start, line_y, line_x_end, line_y + 5],
            radius=2, fill=line_color,
        )
        line_y += 14


def build_icon():
    size = 512
    background = draw_gradient(size, (90, 140, 255), (130, 90, 230))
    background = background.convert("RGBA")
    mask = draw_rounded_mask(size, radius=120, margin=24)

    canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    canvas.paste(background, (0, 0), mask)

    # Two overlapping document pages, back-left then front-right.
    page_width = 200
    page_height = 250
    center_x = size // 2
    center_y = size // 2 + 10

    back_left = center_x - page_width // 2 - 30
    back_top = center_y - page_height // 2 - 20
    draw_page(
        canvas,
        [back_left, back_top, back_left + page_width, back_top + page_height],
        fill=(235, 240, 255, 255),
        corner_size=36,
        shadow_offset=4,
    )

    front_left = center_x - page_width // 2 + 30
    front_top = center_y - page_height // 2 + 20
    draw_page(
        canvas,
        [front_left, front_top, front_left + page_width, front_top + page_height],
        fill=(255, 255, 255, 255),
        corner_size=36,
        shadow_offset=6,
    )

    icon_sizes = [(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)]
    canvas.save("icon.ico", format="ICO", sizes=icon_sizes)
    canvas.resize((256, 256), Image.LANCZOS).save("icon_preview.png")
    print("Saved icon.ico and icon_preview.png")


if __name__ == "__main__":
    build_icon()
