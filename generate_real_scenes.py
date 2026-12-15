import os, re, math, subprocess
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, DUR = 1280, 720, 24, 18
FRAMES = FPS * DUR
os.makedirs("public/scenes", exist_ok=True)

scenes = sorted(set(re.findall(r"scene-[0-9A-Za-z_-]+\.mp4",
    "\n".join(open(os.path.join(r, fn), errors="ignore").read()
    for r, _, fs in os.walk("src") for fn in fs if fn.endswith((".ts", ".tsx"))))))
if not scenes:
    scenes = [f"scene-{i:02d}.mp4" for i in range(1, 23)]

logo = None
for lp in ["public/logo.png", "public/images/logo.png"]:
    if os.path.exists(lp):
        im = Image.open(lp).convert("RGBA")
        im.putdata([(255,255,255,0) if (r>235 and g>235 and b>235) else (r,g,b,a) for r,g,b,a in im.getdata()])
        im = im.crop(im.getbbox() or (0,0,im.width,im.height))
        logo = im.resize((88, 88), Image.Resampling.LANCZOS)
        break

try:
    font_b = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 21)
    font_s = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 17)
except:
    font_b = font_s = ImageFont.load_default()

VISUAL_SPECS = [
    ("GLOBAL TELECOM INFRASTRUCTURE", "towers_mesh", (0, 225, 255)),
    ("SUBSEA FIBER, OPEN RAN & SATELLITE LINKS", "subsea_cable", (0, 255, 190)),
    ("TWO WALLS OF AUTOMATION", "two_walls", (255, 175, 0)),
    ("AI HALLUCINATION & BGP OUTAGE RISK", "hallucination_alert", (255, 70, 70)),
    ("CLASSICAL SOLVER EXPONENTIAL LIMITS (2^N)", "exp_wall", (255, 120, 50)),
    ("ZERAOS NEURO-SYMBOLIC ARCHITECTURE", "zeraos_core", (0, 235, 255)),
    ("NEURO-SYMBOLIC CYBER-PHYSICAL TELECOM", "cyber_physical", (80, 220, 255)),
    ("LIVE 5G/6G BEAMFORMING & SPECTRUM", "mimo_beams", (0, 255, 160)),
    ("CLASSICAL GPU BILLING & CDR PIPELINE", "gpu_pipeline", (100, 190, 255)),
    ("HYBRID QUANTUM QAOA / ISING SOLVER", "quantum_qpu", (190, 130, 255)),
    ("Z3 MATHEMATICAL PROOF GATE (PRE-CHECK)", "z3_shield", (0, 255, 150)),
    ("CEGAR SELF-REPAIR & SAGA ROLLBACK", "cegar_heal", (0, 230, 255)),
    ("SOVEREIGNTY & TELECOM REGULATION", "sovereign_fence", (255, 205, 0)),
    ("GDPR DATA RESIDENCY (EU-WEST-1)", "gdpr_reroute", (0, 255, 160)),
    ("POST-QUANTUM CRYPTO (FIPS-203 ML-KEM-1024)", "pqc_lattice", (170, 140, 255)),
    ("IMMUTABLE ED25519 WORM MERKLE LEDGER", "merkle_chain", (0, 255, 180)),
    ("LEO SATELLITE HANDOVERS (27,000 KM/H)", "leo_orbit", (0, 215, 255)),
    ("CRDT OFFLINE-FIRST EDGE RESILIENCE", "crdt_sync", (100, 240, 200)),
    ("SEISMIC COASTAL CABLE DISASTER FAILOVER", "seismic_quake", (255, 85, 85)),
    ("DUAL-DIRECTOR MULTI-SIG CARRIER CLEARING", "multisig_vault", (255, 210, 0)),
    ("LEGACY 2AM WINDOWS VS ZERAOS AUTONOMY", "legacy_vs_zeraos", (0, 240, 255)),
    ("DETERMINISTIC ZERO-OUTAGE FUTURE", "final_constellation", (0, 255, 175)),
]

def draw_unique_frame(draw, kind, col, t):
    cx, cy = W // 2, H // 2 - 15
    if kind == "towers_mesh":
        pts = [(240, 480), (480, 260), (640, 460), (820, 250), (1040, 480)]
        for i in range(len(pts)):
            for j in range(i+1, len(pts)):
                draw.line([pts[i], pts[j]], fill=(20, 90, 130), width=2)
        for idx, (x, y) in enumerate(pts):
            r = 14 + math.sin(t*4 + idx)*4
            draw.ellipse((x-r, y-r, x+r, y+r), fill=col, outline=(255,210,0), width=2)
    elif kind == "subsea_cable":
        for lane in range(-1, 2):
            pts = [(140 + x*40, cy + lane*75 + math.sin(x*0.4 + t*3 + lane)*28) for x in range(26)]
            draw.line(pts, fill=col, width=4)
            px = 140 + ((t*320 + lane*180) % 1000)
            py = cy + lane*75 + math.sin(((px-140)/40)*0.4 + t*3 + lane)*28
            draw.ellipse((px-8, py-8, px+8, py+8), fill=(255, 220, 0))
    elif kind == "two_walls":
        draw.rectangle((450, 170, 485, 510), fill=(255, 80, 80))
        draw.rectangle((795, 170, 830, 510), fill=(255, 175, 0))
        bx = 220 + ((t*140) % 210)
        draw.ellipse((bx-16, 325, bx+16, 355), fill=(0, 225, 255))
        draw.text((385, 130), "WALL 1: HALLUCINATION   |   WALL 2: NP-HARD", font=font_s, fill=(255, 210, 120))
    elif kind == "hallucination_alert":
        for r in range(1, 5):
            rad = ((t*110 + r*55) % 210) + 20
            draw.ellipse((cx-rad, cy-rad, cx+rad, cy+rad), outline=col, width=3)
        draw.polygon([(cx, cy-70), (cx-75, cy+55), (cx+75, cy+55)], outline=(255,220,0), width=4)
        draw.text((cx-6, cy-25), "!", font=font_b, fill=(255,220,0))
    elif kind == "exp_wall":
        pts = [(260 + i*38, 490 - min(310, int(1.38**i * 6))) for i in range(18)]
        draw.line(pts, fill=col, width=5)
        draw.line([(260, 490), (960, 490)], fill=(120,150,180), width=2)
        draw.line([(260, 170), (260, 490)], fill=(120,150,180), width=2)
        draw.text((540, 210), "O(2^N) COMBINATORIAL EXPLOSION", font=font_s, fill=(255, 190, 100))
    elif kind == "zeraos_core":
        for r, sp in [(175, 1.2), (125, -1.8), (75, 2.5)]:
            a0 = (t * sp * 60) % 360
            draw.arc((cx-r, cy-r, cx+r, cy+r), a0, a0+250, fill=col, width=5)
        draw.ellipse((cx-36, cy-36, cx+36, cy+36), fill=(255, 205, 0))
    elif kind == "cyber_physical":
        for i in range(6):
            ang = t*0.8 + i*(math.pi/3)
            x, y = cx + math.cos(ang)*220, cy + math.sin(ang)*140
            draw.line([(cx, cy), (x, y)], fill=(40, 160, 210), width=3)
            draw.rectangle((x-24, y-18, x+24, y+18), fill=(12, 30, 55), outline=col, width=2)
        draw.ellipse((cx-45, cy-45, cx+45, cy+45), fill=(0, 180, 255), outline=(255,210,0), width=3)
    elif kind == "mimo_beams":
        draw.polygon([(300, 210), (260, 490), (340, 490)], outline=col, width=3)
        for b in range(-4, 5):
            ty = cy + b*38 + math.sin(t*3 + b)*20
            draw.line([(300, 210), (960, ty)], fill=col if b%2==0 else (255,210,0), width=3)
            draw.ellipse((950, ty-10, 970, ty+10), fill=(0,255,170))
    elif kind == "gpu_pipeline":
        for col_i in range(4):
            bx = 280 + col_i*200
            draw.rounded_rectangle((bx-65, cy-90, bx+65, cy+90), radius=14, fill=(14,28,52), outline=col, width=3)
            for bar in range(4):
                w_b = int(30 + abs(math.sin(t*5 + col_i + bar))*70)
                draw.rectangle((bx-50, cy-60+bar*35, bx-50+w_b, cy-42+bar*35), fill=(0,230,255))
    elif kind == "quantum_qpu":
        draw.rounded_rectangle((cx-210, cy-160, cx+210, cy+160), radius=20, fill=(18,14,42), outline=col, width=3)
        for gx in range(-140, 141, 70):
            for gy in range(-100, 101, 50):
                p = math.sin(t*6 + gx + gy)*5
                draw.ellipse((cx+gx-11-p, cy+gy-11-p, cx+gx+11+p, cy+gy+11+p), fill=col, outline=(255,215,0), width=2)
    elif kind == "z3_shield":
        pts = [(cx, cy-150), (cx+135, cy-80), (cx+110, cy+90), (cx, cy+165), (cx-110, cy+90), (cx-135, cy-80)]
        draw.polygon(pts, fill=(10, 38, 35), outline=col, width=5)
        draw.line([(cx-45, cy+5), (cx-10, cy+45), (cx+60, cy-40)], fill=(0,255,150), width=8)
    elif kind == "cegar_heal":
        healed = (int(t) % 5) >= 2
        draw.line([(260, cy-40), (1020, cy-40)], fill=(0,255,160) if healed else (255,65,65), width=6)
        draw.line([(260, cy-40), (cx, cy+115), (1020, cy-40)], fill=col, width=4)
        for nx, ny in [(260, cy-40), (1020, cy-40), (cx, cy+115)]:
            draw.ellipse((nx-18, ny-18, nx+18, ny+18), fill=(255,210,0))
    elif kind == "sovereign_fence":
        draw.ellipse((cx-185, cy-155, cx+185, cy+155), outline=col, width=4)
        for i in range(8):
            ang = t*1.1 + i*(math.pi/4)
            x, y = cx + math.cos(ang)*140, cy + math.sin(ang)*115
            draw.ellipse((x-10, y-10, x+10, y+10), fill=(0,255,170))
    elif kind == "gdpr_reroute":
        draw.rounded_rectangle((220, cy-105, 530, cy+105), radius=16, outline=(255,70,70), width=3)
        draw.text((265, cy-10), "US-CENTRAL [BLOCKED]", font=font_s, fill=(255,90,90))
        draw.rounded_rectangle((750, cy-105, 1060, cy+105), radius=16, outline=col, width=3)
        draw.text((795, cy-10), "EU-WEST-1 [SAT SAFE]", font=font_s, fill=col)
        draw.line([(530, cy), (750, cy)], fill=col, width=5)
    elif kind == "pqc_lattice":
        for x in range(360, 921, 112):
            for y in range(200, 481, 70):
                off = math.sin(t*3 + x*0.02 + y*0.02)*12
                draw.rectangle((x-16+off, y-16, x+16+off, y+16), outline=col, width=2)
    elif kind == "merkle_chain":
        for b in range(5):
            bx = 240 + b*200
            draw.rounded_rectangle((bx-65, cy-55, bx+65, cy+55), radius=12, fill=(10,32,48), outline=col, width=3)
            draw.text((bx-42, cy-10), f"BLK #{b+1}", font=font_s, fill=(255,215,0))
            if b < 4:
                draw.line([(bx+65, cy), (bx+135, cy)], fill=(0,255,170), width=4)
    elif kind == "leo_orbit":
        draw.ellipse((cx-135, cy-135, cx+135, cy+135), fill=(12,48,102), outline=col, width=4)
        for s in range(3):
            ang = t*(1.4 + s*0.3) + s*2.1
            sx, sy = cx + math.cos(ang)*285, cy + math.sin(ang)*(95+s*28)
            draw.ellipse((cx-285, cy-(95+s*28), cx+285, cy+(95+s*28)), outline=(28,85,130), width=1)
            draw.rectangle((sx-12, sy-7, sx+12, sy+7), fill=(255,215,0))
            draw.line([(sx, sy), (cx+math.cos(ang)*65, cy+math.sin(ang)*45)], fill=(0,255,170), width=2)
    elif kind == "crdt_sync":
        nodes = [(340, 240), (940, 240), (340, 460), (940, 460)]
        for i in range(4):
            for j in range(i+1, 4):
                draw.line([nodes[i], nodes[j]], fill=col, width=3)
        for x, y in nodes:
            draw.ellipse((x-28, y-28, x+28, y+28), fill=(14,34,58), outline=(255,210,0), width=3)
    elif kind == "seismic_quake":
        for r in range(1, 5):
            rad = ((t*105 + r*45) % 190) + 15
            draw.ellipse((420-rad, cy-rad, 420+rad, cy+rad), outline=col, width=3)
        draw.line([(420, cy), (880, cy-110)], fill=(0,255,170), width=5)
        draw.ellipse((860, cy-130, 900, cy-90), fill=(255,215,0))
    elif kind == "multisig_vault":
        draw.ellipse((cx-125, cy-125, cx+125, cy+125), outline=col, width=5)
        draw.rectangle((310, cy-35, 450, cy+35), outline=(0,255,170), width=3)
        draw.text((335, cy-10), "SIG 1 OK", font=font_s, fill=(0,255,170))
        draw.rectangle((830, cy-35, 970, cy+35), outline=(0,255,170), width=3)
        draw.text((855, cy-10), "SIG 2 OK", font=font_s, fill=(0,255,170))
    elif kind == "legacy_vs_zeraos":
        draw.rounded_rectangle((220, cy-115, 560, cy+115), radius=16, outline=(255,80,80), width=3)
        draw.text((265, cy-10), "LEGACY: 2AM WINDOW", font=font_s, fill=(255,100,100))
        draw.rounded_rectangle((720, cy-115, 1060, cy+115), radius=16, outline=col, width=3)
        draw.text((760, cy-10), "ZERAOS: 0ms VERIFIED", font=font_s, fill=col)
    else:
        for i in range(12):
            ang = t*0.7 + i*(math.pi/6)
            x, y = cx + math.cos(ang)*240, cy + math.sin(ang)*145
            draw.line([(cx, cy), (x, y)], fill=(30, 140, 190), width=2)
            draw.ellipse((x-10, y-10, x+10, y+10), fill=col)
        draw.ellipse((cx-55, cy-55, cx+55, cy+55), fill=(10,30,55), outline=(255,215,0), width=4)

for i, sc in enumerate(scenes):
    title, kind, col = VISUAL_SPECS[i % len(VISUAL_SPECS)]
    out_path = os.path.join("public/scenes", sc)
    cmd = [
        "ffmpeg", "-y", "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{W}x{H}", "-pix_fmt", "rgb24", "-r", str(FPS),
        "-i", "-", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "20",
        "-pix_fmt", "yuv420p", out_path
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(FRAMES):
        t = f / FPS
        img = Image.new("RGB", (W, H), (5, 11, 22))
        draw = ImageDraw.Draw(img)
        for gx in range(0, W, 80):
            draw.line([(gx, 0), (gx, H)], fill=(13, 24, 42), width=1)
        for gy in range(0, H, 80):
            draw.line([(0, gy), (W, gy)], fill=(13, 24, 42), width=1)
        draw.text((60, 42), title, font=font_b, fill=col)
        draw_unique_frame(draw, kind, col, t)
        if logo:
            img.paste(logo, (W - 125, 32), logo)
        proc.stdin.write(img.tobytes())
    proc.stdin.close()
    proc.wait()
