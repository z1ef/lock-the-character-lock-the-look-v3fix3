import os

FORMULA = """LOCK LOOK FORMULA
1 REF: 3-view sheet (front/3-4/profile, 1024px, flat light). Anchors: face+eyes+mark, hair, outfit(3 items), palette(3 hex), proportions. Save ref.png+seed.
2 SHOT: [REF]+[CHAR anchors verbatim]+[ACTION 1 verb]+[CAM lens/move]+[LIGHT]+[STYLE]+NEG limbs/morph/text. CHAR block identical each shot.
3 LOCK: fixed seed, ref weight .75-.85, denoise .35-.45, same wardrobe/prop/bg unless scripted; last frame = next ref at cuts; change 1 variable/take.
4 SOUND: voice(pitch/pace/accent, 10s sample), <=12 words/shot, lip-sync 0-80ms, ambience -24dB, music -18dB, SFX -12dB, duck -6dB under speech.
5 QC: upscale 2x, interp 24/30fps, 5 frames/shot: face/hands/flicker/sync/wardrobe; export H.264 CRF18 1080p.
6 FIX: drift->raise ref weight; morph->shot <5s; sync->re-time audio; style shift->restore seed/style; flicker->lower denoise+smooth.
EX: [REF Mia] Mia, red bob, green eyes, teal jacket, walks to window, 35mm push-in, soft window light, cinematic, NEG morph/text."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)

if __name__ == "__main__":
    main()
