import os

ENTRY = """LOCK: Pip,8, round face, teal bob, amber eyes, freckles, red scarf, navy overalls, 3-head proportions.
1 REF: Front/side/back/3-4 +6 expressions, neutral light; save palette/outfit/prop list; reuse best 3 refs each shot, never regenerate identity.
2 PROMPT: [Pip+anchors],[action/emotion],[set],[camera lens/move],[lighting],[soft-3D style]; negative:morph,extra fingers,hair/outfit change,watermark.
3 CONTINUITY: Fixed seed/model; ref/LoRA/adapter 0.7-0.9 if supported; lock wardrobe/props/background; cut on action, match eyeline/direction, bridge 6-12f dissolve.
4 SOUND: One voice profile (bright child,+5% pitch); TTS/record lines first, 2.5 words/s, marked pauses; lip-sync to waveform/check plosives; ambience -24dB, music -18dB ducked, SFX on hits.
5 QC: Upscale 2x, interpolate 24/30fps, deflicker, repair hands/faces; export 1080x1920/16:9 H.264, -14 LUFS.
6 FIX: Drift:raise ref/lower motion. Flicker:same seed+deflicker. Bad sync:retime audio. Mush:shorter shot, simpler action."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
