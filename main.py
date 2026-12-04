import os

ENTRY = """7-day plan, no equipment. Move slowly, never force; stop on pain, tingling, numbness, dizziness. Each day under 5 min.
Daily: sit tall, feet flat, shoulders down 10s; chin tuck (chin straight back) 4x5s; eyes: far 6m 20s, blink 10x 20s; breathe in 4s out 6s x4.
Mon 10:30 Stiff neck: ear-to-shoulder 20s/side; head turns 3x5s/side; shoulder rolls 10x; shrugs 6x.
Tue 13:10 after lunch, shoulders: chest opener 20s x2; blade squeeze 8x5s; arm across chest 20s/side; reach up 3x10s.
Wed 15:00 Mouse wrists: wrist stretch up/down 20s/hand; wrist circles 8x; finger spreads 10x; jaw loose 20s.
Thu 11:00 Stiff back: cat-cow, round-arch 6x; twist 20s/side; side bend 15s/side; reach up 2x10s.
Fri 10:30 Stiff legs, stand, hold desk: step back, hip stretch 30s/side; heel raises 12x; ankle circles 8x.
Sat 11:00 Slouch: blade squeeze 10x5s; chest opener 20s x2; twist 15s/side; screen eye-level.
Sun 16:30 Reset: palms on eyes, no press 30s; ear-to-shoulder 15s/side; chest opener 5x5s; twist 15s/side."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
