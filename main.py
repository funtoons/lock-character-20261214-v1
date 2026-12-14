import os

ENTRY = """LOCK THE CHARACTER (swap Mina)
1 SHEET: front/3-4/profile/back, 6 expressions, 3 poses, flat light; best=HERO.
2 ANCHORS verbatim: "Mina,9, round face, amber eyes, left-cheek mole, black bob+red clip, teal hoodie, red sneakers, 4-head body"; palette teal/cream/red.
3 SHOT=[ANCHORS]+[action/emotion]+[set/props]+[shot/lens/move]+[light]+"flat 2D, clean lines"; NEG: new hair/outfit, morph face, extra fingers, text.
4 LOCK: same seed+HERO img2vid (char .8/style .5); LoRA/adapter from 20 crops if avail; last frame N=first N+1; wardrobe/prop/bg ledger; cut on action, match eyeline.
5 VOICE: 30s ref, one clone preset (bright, calm), -14 LUFS; dialogue first, 12 chars/s max, lip-sync phonemes+blink; ambience -24dB, music -18dB under speech, SFX on contact.
6 FINISH: 720p>2x upscale, 24fps interpolation, deflicker, inpaint hands/face; REJECT if mole/clip/outfit/hands move; 1080x1920 H.264 CRF16/AAC192k, captions on.
FIX drift:raise ref. Flicker:deflicker+shorter. Lips:re-time only."""


def main():
    # Gate: 1..1000 UTF-8 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 1000 and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
