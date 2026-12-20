#!/usr/bin/env python3
"""
Flagship README Studio Visual & Motion Kit (agentskills.io — awesome-assem-readme-skill)

Reusable studio rendering helpers for building publication-grade GitHub README assets:
1. Social Preview & Hero Banner (1280x640 PNG, <1MB, >=64px safe margins for GitHub/LinkedIn/X/WhatsApp)
   featuring a staggered 3D-feel fan of real project visuals (screenshots, PDF pages, terminal captures).
2. Multi-Panel Real Output Showcase Spread (1440x780 PNG) with soft elevation shadows and caption pills.
3. High-FPS 2-Pass PaletteGen GIF Encoder via ffmpeg + Automatic Multi-Frame QC Contact Sheet builder.

Usage examples:
  # Build dual-purpose 1280x640 Hero + Social Preview card from 1-3 real project screenshots
  python3 scripts/readme_studio_kit.py social \
    --title "My Project" --accent-word "Project" \
    --eyebrow "OPEN SOURCE  •  MIT LICENSE" \
    --subtitle "One-line value proposition that explains what it actually solves." \
    --platforms "macOS  •  Linux  •  Windows" \
    --pills "Zero Config,Type-Safe,MIT License" \
    --repo-url "github.com/user/my-project" \
    --images screen1.png,screen2.png,screen3.png \
    --output assets/social-preview.png

  # Build 1440x780 multi-panel showcase spread from 2-4 real screenshots
  python3 scripts/readme_studio_kit.py spread \
    --heading "Real Output Showcase" \
    --subheading "Captured directly from production output" \
    --images img1.png,img2.png,img3.png \
    --labels "01 • Cover,02 • Interactive Mode,03 • Export" \
    --output assets/showcase-spread.png

  # Encode a folder of PNG frames (f_0000.png ...) into a crisp <2.5MB GitHub GIF + QC sheet
  python3 scripts/readme_studio_kit.py gif \
    --frames-dir /tmp/my_frames --fps 14 \
    --output assets/demo.gif --qc-out /tmp/qc_demo.png
"""

import argparse
import os
import subprocess
from PIL import Image, ImageDraw, ImageFilter, ImageFont


def hex_to_rgb(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))


def load_font(size: int, bold: bool = False):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
    ]
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def make_studio_backdrop(w: int, h: int, bg_hex: str, primary_hex: str, secondary_hex: str) -> Image.Image:
    """Create a deep architectural studio backdrop with ambient glows, subtle grid, and top accent bar."""
    bg_rgb = hex_to_rgb(bg_hex)
    p_rgb = hex_to_rgb(primary_hex)
    s_rgb = hex_to_rgb(secondary_hex)

    bg = Image.new("RGBA", (w, h), (*bg_rgb, 255))
    glow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((-120, -140, int(w * 0.52), int(h * 0.80)), fill=(*p_rgb, 44))
    gd.ellipse((int(w * 0.58), int(h * 0.30), w + 160, h + 160), fill=(*s_rgb, 36))
    glow = glow.filter(ImageFilter.GaussianBlur(radius=80))
    canvas = Image.alpha_composite(bg, glow)

    grid = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    grd = ImageDraw.Draw(grid)
    for x in range(0, w, 40):
        grd.line((x, 0, x, h), fill=(148, 163, 184, 14), width=1)
    for y in range(0, h, 40):
        grd.line((0, y, w, y), fill=(148, 163, 184, 14), width=1)
    canvas = Image.alpha_composite(canvas, grid)

    bar = Image.new("RGBA", (w, 5), (0, 0, 0, 0))
    bd = ImageDraw.Draw(bar)
    for x in range(w):
        t = x / float(max(1, w - 1))
        col = tuple(int(p_rgb[i] + (s_rgb[i] - p_rgb[i]) * t) for i in range(3))
        bd.line((x, 0, x, 5), fill=(*col, 230))
    canvas.alpha_composite(bar, (0, 0))
    return canvas


def _place_staggered_card(canvas: Image.Image, img_path: str, target_w: int, x: int, y: int, angle: float, border_rgba):
    src = Image.open(img_path).convert("RGBA")
    target_h = int(round(target_w * (src.height / src.width)))
    # Cap height cleanly so wide and tall screenshots both look balanced
    if target_h > 420:
        target_h = 420
        target_w = int(round(target_h * (src.width / src.height)))
    resized = src.resize((target_w, target_h), Image.Resampling.LANCZOS)

    mask = Image.new("L", (target_w, target_h), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, target_w, target_h), radius=12, fill=255)
    card = Image.new("RGBA", (target_w, target_h), (0, 0, 0, 0))
    card.paste(resized, (0, 0), mask)
    ImageDraw.Draw(card).rounded_rectangle((0, 0, target_w - 1, target_h - 1), radius=12, outline=border_rgba, width=2)

    pad = 40
    holder = Image.new("RGBA", (target_w + pad * 2, target_h + pad * 2), (0, 0, 0, 0))
    holder.paste(card, (pad, pad), card)
    rot = holder.rotate(angle, resample=Image.Resampling.BICUBIC, expand=True)

    sh_alpha = rot.split()[3].point(lambda a: int(a * 0.55))
    sh = Image.new("RGBA", rot.size, (0, 0, 0, 0))
    sh.paste((0, 0, 0, 255), (0, 0), sh_alpha)
    sh = sh.filter(ImageFilter.GaussianBlur(radius=16))

    canvas.alpha_composite(sh, (x + 8, y + 14))
    canvas.alpha_composite(rot, (x, y))


def cmd_social(args):
    """Render a dual-purpose 1280x640 GitHub Social Preview & Hero Banner."""
    W, H = 1280, 640
    p_rgb = hex_to_rgb(args.primary)
    s_rgb = hex_to_rgb(args.secondary)
    canvas = make_studio_backdrop(W, H, args.bg, args.primary, args.secondary)

    imgs = [p.strip() for p in args.images.split(",") if p.strip() and os.path.isfile(p.strip())]
    if len(imgs) >= 3:
        _place_staggered_card(canvas, imgs[2], 230, 912, 118, -6.5, (*s_rgb, 150))
        _place_staggered_card(canvas, imgs[1], 242, 804, 86, -2.0, (*p_rgb, 160))
        _place_staggered_card(canvas, imgs[0], 256, 692, 66, 3.0, (*p_rgb, 220))
    elif len(imgs) == 2:
        _place_staggered_card(canvas, imgs[1], 265, 860, 110, -4.5, (*s_rgb, 160))
        _place_staggered_card(canvas, imgs[0], 280, 710, 72, 2.5, (*p_rgb, 220))
    elif len(imgs) == 1:
        _place_staggered_card(canvas, imgs[0], 440, 720, 95, -1.5, (*p_rgb, 220))

    d = ImageDraw.Draw(canvas, "RGBA")
    lx = 74
    d.ellipse((lx, 84, lx + 10, 94), fill=(*p_rgb, 255))
    d.text((lx + 20, 81), args.eyebrow, font=load_font(13, True), fill=(*p_rgb, 255))

    # Split title cleanly into up to 2 lines, highlighting accent_word if provided
    f_title = load_font(56, True)
    words = args.title.split()
    mid = max(1, (len(words) + 1) // 2) if len(words) >= 3 else len(words)
    lines = [" ".join(words[:mid])]
    if mid < len(words):
        lines.append(" ".join(words[mid:]))

    ty = 122
    for line in lines:
        cx = lx
        for w_tok in line.split():
            tok = w_tok + " "
            col = (*p_rgb, 255) if (args.accent_word and w_tok.lower() == args.accent_word.lower()) else (248, 250, 252, 255)
            d.text((cx, ty), tok, font=f_title, fill=col)
            cx += int(d.textlength(tok, font=f_title))
        ty += 68

    d.rounded_rectangle((lx, ty + 8, lx + 112, ty + 13), radius=3, fill=(*s_rgb, 255))

    # Wrap subtitle cleanly within 560px
    f_sub = load_font(20, False)
    sub_words = args.subtitle.split()
    sub_lines, cur = [], ""
    for sw in sub_words:
        test = (cur + " " + sw).strip()
        if d.textlength(test, font=f_sub) <= 560:
            cur = test
        else:
            if cur:
                sub_lines.append(cur)
            cur = sw
    if cur:
        sub_lines.append(cur)

    sy = ty + 34
    for sl in sub_lines[:2]:
        d.text((lx, sy), sl, font=f_sub, fill=(226, 232, 240, 255))
        sy += 30

    if args.platforms:
        d.text((lx, sy + 12), args.platforms, font=load_font(14, True), fill=(148, 163, 184, 255))

    pills = [p.strip() for p in args.pills.split(",") if p.strip()][:3]
    px, py = lx, 440
    f_pill = load_font(13, True)
    pill_cols = [p_rgb, s_rgb, (16, 185, 129)]
    for idx, label in enumerate(pills):
        col = pill_cols[idx % len(pill_cols)]
        pw = int(d.textlength(label, font=f_pill)) + 30
        d.rounded_rectangle((px, py, px + pw, py + 34), radius=17, fill=(15, 38, 68, 235), outline=(*col, 170), width=1)
        d.text((px + 15, py + 9), label, font=f_pill, fill=(241, 245, 249, 255))
        px += pw + 12

    d.line((lx, 542, 650, 542), fill=(*p_rgb, 60), width=1)
    d.text((lx, 560), args.repo_url, font=load_font(15, True), fill=(203, 213, 225, 255))

    os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
    canvas.convert("RGB").save(args.output, optimize=True)
    print(f"OK social-preview: {args.output} (1280x640, {os.path.getsize(args.output):,} bytes)")


def cmd_spread(args):
    """Render a 1440x780 multi-panel studio output showcase spread."""
    W, H = 1440, 780
    p_rgb = hex_to_rgb(args.primary)
    canvas = make_studio_backdrop(W, H, args.bg, args.primary, args.secondary)
    d = ImageDraw.Draw(canvas, "RGBA")

    d.text((54, 34), "REAL OUTPUT SHOWCASE", font=load_font(12, True), fill=(*p_rgb, 255))
    d.text((54, 52), args.heading, font=load_font(24, True), fill=(248, 250, 252, 255))
    if args.subheading:
        sw = d.textlength(args.subheading, font=load_font(14, False))
        d.text((W - 54 - sw, 60), args.subheading, font=load_font(14, False), fill=(148, 163, 184, 255))

    imgs = [p.strip() for p in args.images.split(",") if p.strip() and os.path.isfile(p.strip())][:4]
    labels = [l.strip() for l in args.labels.split(",")] if args.labels else [f"0{i+1}" for i in range(len(imgs))]
    n = max(1, len(imgs))
    gap = 28
    max_row_w = W - 108
    card_w = min(420, (max_row_w - gap * (n - 1)) // n)
    sample = Image.open(imgs[0])
    card_h = min(470, int(round(card_w * (sample.height / sample.width))))
    total_w = n * card_w + (n - 1) * gap
    start_x = (W - total_w) // 2
    top_y = 132

    for i, img_path in enumerate(imgs):
        x = start_x + i * (card_w + gap)
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle((x + 4, top_y + 10, x + card_w + 4, top_y + card_h + 10), radius=10, fill=(0, 0, 0, 145))
        canvas = Image.alpha_composite(canvas, sh.filter(ImageFilter.GaussianBlur(radius=14)))

        thumb = Image.open(img_path).convert("RGBA").resize((card_w, card_h), Image.Resampling.LANCZOS)
        mask = Image.new("L", (card_w, card_h), 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, card_w, card_h), radius=10, fill=255)
        canvas.paste(thumb, (x, top_y), mask)

        d = ImageDraw.Draw(canvas, "RGBA")
        d.rounded_rectangle((x, top_y, x + card_w, top_y + card_h), radius=10, outline=(*p_rgb, 100), width=1)
        lbl = labels[i] if i < len(labels) else f"0{i+1}"
        d.rounded_rectangle((x, top_y + card_h + 18, x + card_w, top_y + card_h + 48), radius=8, fill=(15, 34, 64, 220), outline=(*p_rgb, 60), width=1)
        tw = d.textlength(lbl, font=load_font(12, True))
        d.text((x + (card_w - tw) / 2, top_y + card_h + 26), lbl, font=load_font(12, True), fill=(226, 232, 240, 255))

    os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
    canvas.convert("RGB").save(args.output, optimize=True)
    print(f"OK showcase-spread: {args.output} (1440x780, {os.path.getsize(args.output):,} bytes)")


def cmd_gif(args):
    """Encode PNG sequence (f_%04d.png) into a crisp 2-pass palettegen GIF and optional QC sheet."""
    palette = os.path.join(args.frames_dir, "palette.png")
    inp = os.path.join(args.frames_dir, "f_%04d.png")
    os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
    subprocess.run([
        "ffmpeg", "-y", "-framerate", str(args.fps), "-i", inp,
        "-vf", "palettegen=max_colors=192:stats_mode=diff", palette
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    subprocess.run([
        "ffmpeg", "-y", "-framerate", str(args.fps), "-i", inp, "-i", palette,
        "-lavfi", "paletteuse=dither=bayer:bayer_scale=3:diff_mode=rectangle", args.output
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if os.path.exists(palette):
        os.remove(palette)

    if args.qc_out:
        im = Image.open(args.output)
        n = getattr(im, "n_frames", 1)
        picks = [0, n // 3, (2 * n) // 3, max(0, n - 1)]
        tiles = []
        tw = 480
        for idx in picks:
            im.seek(idx)
            fr = im.convert("RGB")
            th = int(round(tw * (fr.height / fr.width)))
            tiles.append(fr.resize((tw, th), Image.Resampling.LANCZOS))
        sheet = Image.new("RGB", (tw * 2 + 30, tiles[0].height * 2 + 30), (20, 26, 38))
        for i, t in enumerate(tiles):
            sheet.paste(t, (10 + (i % 2) * (tw + 10), 10 + (i // 2) * (t.height + 10)))
        sheet.save(args.qc_out)
    print(f"OK gif: {args.output} ({os.path.getsize(args.output):,} bytes)")


def main():
    ap = argparse.ArgumentParser(description="Awesome Assem README Studio Visual & Motion Kit")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_soc = sub.add_parser("social", help="Render 1280x640 Dual-Purpose Hero & GitHub Social Preview PNG")
    p_soc.add_argument("--title", required=True)
    p_soc.add_argument("--accent-word", default="")
    p_soc.add_argument("--eyebrow", default="OPEN SOURCE  •  MIT LICENSE")
    p_soc.add_argument("--subtitle", required=True)
    p_soc.add_argument("--platforms", default="")
    p_soc.add_argument("--pills", default="")
    p_soc.add_argument("--repo-url", required=True)
    p_soc.add_argument("--images", default="", help="Comma-separated paths to 1-3 real project screenshots")
    p_soc.add_argument("--bg", default="#060E1F")
    p_soc.add_argument("--primary", default="#00D2FF")
    p_soc.add_argument("--secondary", default="#F59E0B")
    p_soc.add_argument("--output", required=True)
    p_soc.set_defaults(func=cmd_social)

    p_sp = sub.add_parser("spread", help="Render 1440x780 Multi-Panel Real Output Showcase Spread PNG")
    p_sp.add_argument("--heading", required=True)
    p_sp.add_argument("--subheading", default="")
    p_sp.add_argument("--images", required=True, help="Comma-separated paths to 2-4 real project images")
    p_sp.add_argument("--labels", default="")
    p_sp.add_argument("--bg", default="#060E1F")
    p_sp.add_argument("--primary", default="#00D2FF")
    p_sp.add_argument("--secondary", default="#F59E0B")
    p_sp.add_argument("--output", required=True)
    p_sp.set_defaults(func=cmd_spread)

    p_gif = sub.add_parser("gif", help="Encode PNG frame sequence to crisp 2-pass palettegen GitHub GIF")
    p_gif.add_argument("--frames-dir", required=True)
    p_gif.add_argument("--fps", type=int, default=14)
    p_gif.add_argument("--output", required=True)
    p_gif.add_argument("--qc-out", default="")
    p_gif.set_defaults(func=cmd_gif)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
