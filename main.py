import os

ENTRY = """7-day desk-break plan, no equipment, 4 min/day. Move slowly, never force; stop on pain, tingling, numbness, dizziness.
Daily: 1) stretch below. 2) Eyes: look 6m away 20s, blink 10x. 3) Sit tall, feet flat; chin straight back, hold 5s x4. 4) Breathe in through nose 4s, out through mouth 6s x5.
Day 1 10:30 Neck: tilt ear to shoulder 20s/side x2; turn head 5s/side x3; roll shoulders back 10x.
Day 2 13:10 after lunch: squeeze shoulder blades 5s x10; clasp hands behind back, open chest 20s x3.
Day 3 15:00 Wrists: palm up, pull fingers back 20s/hand x2; fingers wide 10x; let jaw drop loose 30s.
Day 4 11:00 Back: seated, round then arch back x6; twist 20s/side; lean to each side 20s/side.
Day 5 10:30 Legs, stand, hold desk: step foot back, calf stretch 30s/side; rise on toes 12x; march 30s.
Day 6 11:00: squeeze shoulder blades 5s x12; cross arms, round shoulders 15s x3; raise screen to eye level.
Day 7 16:30: palms on closed eyes, no press, 30s; ear to shoulder 20s/side; twist 15s/side."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
