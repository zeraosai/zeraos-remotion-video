import os, re, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1280, 720, 24
DUR = 18
FRAMES = W and FPS * DUR

os.makedirs("public/scenes", exist_ok=True)

# src/ से सभी scene-*.mp4 नाम निकालें
scenes = set()
for root, _, files in os.walk("src"):
    for fn in files:
        if fn.endswith((".ts", ".tsx")):
            txt = open(os.path.join(root, fn), errors="ignore").read()
            scenes.update(re.findall(r"scene-[0-9A-Za-z_-]+\.mp4", txt))

scenes = sorted(scenes) if scenes else [f"scene-{i:02d}.mp4" for i in range(1, 23)]
print("Generating real visuals for:", scenes)

logo = None
for lp in ["public/logo.png", "public/images/logo.png"]:
    if os.path.exists(lp):
        im = Image.open(lp).convert("RGBA")
        im.putdata([(255,255,255,0) if (r>235 and g>235 and b>235) else (r,g,b,a) for r,g,b,a in im.getdata()])
        im = im.crop(im.getbbox() or (0,0,im.width,im.height))
        logo = im.resize((90, 90), Image.Resampling.LANCZOS)
        break

try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 20)
except:
    font = ImageFont.load_default()

def render_scene(filename, idx):
    out_path = os.path.join("public/scenes", filename)
    mode = idx % 5
    cmd = [
        "ffmpeg", "-y", "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{W}x{H}", "-pix_fmt", "rgb24", "-r", str(FPS),
        "-i", "-", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "20",
        "-pix_fmt", "yuv420p", out_path
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(FRAMES):
        t = f / FPS
        img = Image.new("RGB", (W, H), (6, 12, 24))
        draw = ImageDraw.Draw(img)

        # साइबर ग्रिड
        for gx in range(0, W, 80):
            draw.line([(gx, 0), (gx, H)], fill=(14, 26, 46), width=1)
        for gy in range(0, H, 80):
            draw.line([(0, gy), (W, gy)], fill=(14, 26, 46), width=1)

        if mode == 1:
            # 5G/6G टावर्स और लाइव RF बीमफॉर्मिंग + फाइबर लिंक
            for tx in [320, 960]:
                draw.polygon([(tx, 180), (tx-45, 520), (tx+45, 520)], outline=(0, 225, 255), width=3)
                for r in range(1, 5):
                    rad = ((t * 85 + r * 45) % 190) + 15
                    draw.arc([tx-rad, 180-rad, tx+rad, 180+rad], 200, 340, fill=(0, 200, 255), width=3)
            draw.line([(320, 520), (640, 420), (960, 520)], fill=(0, 255, 160), width=4)
            px = 320 + ((t * 260) % 640)
            py = 520 - math.sin(((px - 320) / 640) * math.pi) * 100
            draw.ellipse((px-9, py-9, px+9, py+9), fill=(255, 215, 0))
            draw.text((480, 260), "5G/6G BEAMFORMING & FIBER CORE", font=font, fill=(0, 240, 255))

        elif mode == 2:
            # Hybrid Quantum QPU Qubit Lattice
            cx, cy = W // 2, H // 2 - 20
            draw.rounded_rectangle((cx-240, cy-180, cx+240, cy+180), radius=20, fill=(10, 22, 44), outline=(0, 225, 255), width=3)
            for gx in range(-160, 161, 80):
                for gy in range(-120, 121, 60):
                    p = math.sin(t * 5 + gx + gy) * 5
                    draw.ellipse((cx+gx-12-p, cy+gy-12-p, cx+gx+12+p, cy+gy+12+p), fill=(0, 210, 255), outline=(255, 205, 0), width=2)
                    if gx < 160:
                        draw.line([(cx+gx, cy+gy), (cx+gx+80, cy+gy)], fill=(35, 130, 190), width=2)
            draw.text((460, 550), "HYBRID QPU // QAOA ISING SOLVER", font=font, fill=(255, 210, 0))

        elif mode == 3:
            # Z3 Proof Gate & CEGAR Self-Healing Circuit
            healed = (int(t) % 6) >= 2
            draw.line([(260, 320), (1020, 320)], fill=(0, 255, 160) if healed else (255, 65, 65), width=6)
            draw.line([(260, 320), (640, 490), (1020, 320)], fill=(0, 225, 255), width=4)
            for nx, ny in [(260, 320), (1020, 320), (640, 490)]:
                draw.ellipse((nx-20, ny-20, nx+20, ny+20), fill=(255, 205, 0))
            msg = "Z3 PROOF: SAT VERIFIED [CEGAR HEALED]" if healed else "Z3 GATE: UNSAT VIOLATION BLOCKED"
            draw.text((410, 210), msg, font=font, fill=(0, 255, 160) if healed else (255, 85, 85))

        elif mode == 4:
            # LEO Satellites Orbiting Earth & Seismic Disaster Failover
            cx, cy = W // 2, H // 2 - 10
            draw.ellipse((cx-140, cy-140, cx+140, cy+140), fill=(12, 48, 102), outline=(0, 215, 255), width=4)
            for s in range(3):
                ang = t * (1.3 + s * 0.35) + s * 2.1
                rx, ry = 280, 95 + s * 30
                sx, sy = cx + math.cos(ang)*rx, cy + math.sin(ang)*ry
                draw.ellipse((cx-rx, cy-ry, cx+rx, cy+ry), outline=(28, 85, 130), width=1)
                draw.rectangle((sx-12, sy-7, sx+12, sy+7), fill=(255, 215, 0))
                draw.line([(sx, sy), (cx + math.cos(ang)*70, cy + math.sin(ang)*50)], fill=(0, 255, 170), width=2)
            draw.text((430, 560), "LEO SATELLITE NTN // 27,000 KM/H SYNC", font=font, fill=(0, 235, 255))

        else:
            # Sovereign Data Residency & Post-Quantum ML-KEM-1024 Shield
            draw.rounded_rectangle((220, 220, 560, 460), radius=18, outline=(255, 70, 70), width=3)
            draw.text((265, 330), "US-CENTRAL [BLOCKED]", font=font, fill=(255, 90, 90))
            draw.rounded_rectangle((720, 220, 1060, 460), radius=18, outline=(0, 255, 160), width=3)
            draw.text((765, 310), "EU-WEST-1 [SAT SAFE]", font=font, fill=(0, 255, 160))
            draw.text((765, 355), "FIPS-203 ML-KEM-1024", font=font, fill=(0, 225, 255))
            draw.line([(560, 340), (720, 340)], fill=(0, 255, 160), width=5)

        if logo:
            img.paste(logo, (W - 130, 35), logo)

        proc.stdin.write(img.tobytes())
    proc.stdin.close()
    proc.wait()

for i, sc in enumerate(scenes, 1):
    render_scene(sc, i)
