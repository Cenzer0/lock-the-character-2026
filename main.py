"""Lock the Character, Lock the Look: writes the reusable AI video formula.

The formula (992 chars, inside the 1000-char gate) locks one animated
character's identity anchors, shot template, continuity rules, voice and
lip-sync order, finish settings and a troubleshooting line.
"""

import os

ENTRY = """1 SHEET once: front/side/back/¾+6 expressions,grey bg,one light. Anchors verbatim EVERY prompt:"Milo,9,round face,huge amber eyes,teal bob+white streak left,mustard hoodie,red sneakers,head:body1:3,flat cel,thick outline".Hex locked #0E7C86,#E9B44C,#D64545.
2 SHOT=[anchors]+[action/emotion]+[camera wide/med/close+move]+[set/props]+[soft warm light] NEG:"new face,outfit/hair change,extra fingers,realistic,blur,text".
3 CONTINUITY: one seed; sheet as character-ref(IP-Adapter/LoRA,15 crops,w.75) every gen; wardrobe,prop-hand,screen-direction,bg palette fixed/scene; cut on action; last frame=next first-frame ref.
4 SOUND: one voice profile(pitch,150wpm); ≤12 words/shot; voice FIRST,lip-sync to it; room tone always,music−12dB under speech,SFX only on visible action,−14LUFS.
5 FINISH: gen720p,best-of-4,upscale2x,interp24fps,deflicker,inpaint drifting hands/eyes; H.264 1080p24 CRF16 sRGB.
FIX drift→ref↑motion↓·outfit→re-paste anchors+NEG·lips→shorten,audio first·flicker→deflicker,CFG↓"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
