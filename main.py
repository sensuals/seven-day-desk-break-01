import os

ENTRY = """No equipment. Stable chair; hold desk. Gentle, never force; stop if pain, tingling, numbness, eye pain, dizzy. Daily spine (130s): eyes far gaze 6m 20s; far-near thumb 30cm-6m 6x 30s; blink 10x 20s; breathe in 4s out 6s x4 40s; posture chin-tuck 4x5s 20s. Then focus.
Day 1 10:30 Neck: stretch ear-to-shoulder 3x10s/side 60s; neck turns 3x5s/side 30s. =3:40
Day 2 13:10 after lunch Shoulders: cross-body arm 2x15s/side 60s; blade squeeze 8x5s 40s. =3:50
Day 3 15:00 Mouse wrists: stretch flexor/extensor 15s/side, elbow soft 60s; finger spreads 10x 30s. =3:40
Day 4 09:45 Hips, standing: step back, hip flexor 30s/side 60s; heel raises 12 60s. =4:10
Day 5 11:30 Slouch back: seated cat-cow 6 60s; side bend 3x10s/side 60s. =4:10
Day 6 14:20 Legs, standing: calf heel-down 30s/side 60s; ankle point-flex 10x/side 30s. =3:40
Day 7 16:30 Reset seated: palming: palms on closed eyes, no press 30s; reach-up 3x10s 30s; chest opener, clasp hands behind back 5x5s 25s; jaw loose, tongue down 20s. =3:55"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
