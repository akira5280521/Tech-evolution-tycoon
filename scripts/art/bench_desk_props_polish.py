"""Bench desk-prop cleanup and era variants, polish proposal (Dec 23, 2026).

PROPOSAL ART for review. The 3F bench desk props bowl.png, paper.png and
tray.png (Nov 23, 2026) are soft, noisy sprites: bowl.png has 116 colours in
225 opaque pixels and barely separates from the desk. These are hand-placed
1:1 redraws in the same slot boxes, with stepped ramps, tinted outlines and
binary alpha:

  bowl-clean.png        cleaned ceramic coffee mug (proposed default)
  bowl-diner.png        wider 1980s diner mug (era variant, before 1990)
  bowl-travel.png       lidded travel mug (era variant, 2006 and later)
  paper-tractor.png     tractor-feed listing paper (era variant, before 1990)
  paper-notes.png       sticky-note pad and pencil (era variant, 2006 and later)
  tray-compartments.png two-compartment parts tray with screws and a chip

Usage:
  python3 scripts/art/bench_desk_props_polish.py <outdir>
  python3 scripts/art/bench_desk_props_polish.py --check   (compares with public/)
"""
from PIL import Image
T=(0,0,0,0)
def mk(w,h,rows,pal):
    assert len(rows)==h,(h,len(rows))
    im=Image.new('RGBA',(w,h),T)
    for y,r in enumerate(rows):
        assert len(r)==w,(y,len(r),r)
        for x,ch in enumerate(r):
            if ch!='.': im.putpixel((x,y),pal[ch]+(255,))
    return im

# ---- bowl slot (20x14): ceramic coffee mug, straight-on, handle right ----
MUG={
 'o':(34,22,20),     # tinted outline
 'r':(150,124,92),   # rim lip highlight (top-left light)
 'R':(112,90,66),    # rim lip shade
 'i':(44,28,22),     # coffee / inside
 'I':(66,42,28),     # coffee sheen
 'h':(134,110,82),   # body highlight
 'm':(110,88,66),    # body mid
 'd':(84,64,48),     # body shade
 's':(60,44,36),     # body deep shade
 'H':(104,84,62),    # handle
 'c':(40,26,18),     # contact shadow
}
MUG_A=[
"....................",
"....................",
"....oooooooooo......",
"...orrrrrrrrrro.....",
"...oRiiIIIIiiRo.....",
"...ohmmmmmmmddo.....",
"...ohmmmmmmmddoso...",
"...ohmmmmmmmddoHo...",
"...ohmmmmmmmddsoo...",
"...ohmmmmmmmdddo....",
"...osdmmmmmddsso....",
"....oooooooooo......",
".....cccccccc.......",
"....................",
]
MUG_B=[
"....................",
"....................",
"...oooooooooooo.....",
"..orrrrrrrrrrrro....",
"..oRiiiIIIIiiiRo....",
"..ohmmmmmmmmmddo....",
"..ohmmmmmmmmmddoso..",
"..ohmmmmmmmmmddoHo..",
"..ohmmmmmmmmmddsoo..",
"..ohmmmmmmmmmdddo...",
"..osdmmmmmmmmddso...",
"...osddddddddso.....",
"....oooooooooo......",
".....cccccccc.......",
]
MUG_C=[
"....................",
"....................",
"......oooooo........",
"....oorrrrrroo......",
"...oooooooooooo.....",
"...oRhmmmmmmddo.....",
"...ohmmmmmmmddo.....",
"...ohmmmmmmmddo.....",
"....ohmmmmmmddo.....",
"....ohmmmmmmddo.....",
"....osdmmmmddso.....",
".....oooooooo.......",
".....ccccccc........",
"....................",
]

# ---- paper slot (27x10) ----
PAP={
 'o':(62,44,32),
 'h':(168,142,104),
 'm':(146,121,87),
 'd':(118,95,66),
 'l':(96,76,54),   # printed line
 'H':(186,160,118),
 'c':(48,32,22),
 'p':(150,104,48),
 'P':(188,140,72),
 'e':(176,112,104),
 'f':(60,58,66),
}
PAPER_B=[  # tractor-feed listing paper, early era
"...........................",
".ooooooooooooooooooooooooo.",
".oHohmmmmmmmmmmmmmmmmmHodo.",
".oHollllllllllmmmmmmmmHodo.",
".oHommmmmmmmmmmmmmmmmmHodo.",
".oHollllllllllllllmmmmHodo.",
".oHommmmmmmmmmmmmmmmmmHodo.",
".odddddddddddddddddddddddo.",
".ooooooooooooooooooooooooo.",
"...........................",
]
PAPER_C=[
"...........................",
"...........................",
"......ooooooo..............",
"......oHHHHHo..............",
"......oHmmHHo...ooooooooooo",
"......oHmmmmmHo.oPPPpppppfo",
"......oHmmmmmHo.oppppppppeo",
"......ooooooooo.ooooooooooo",
"...........................",
"...........................",
]

# ---- tray slot (20x11): parts tray ----
TRY={
 'o':(16,14,20),
 'r':(92,84,70),
 'm':(62,58,50),
 'd':(40,38,36),
 'k':(24,24,28),
 'g':(120,100,48),  # brass screw
 's':(30,30,34),
 'G':(70,92,60),   # green chip
}
TRAY_B=[  # compartment tray with screws and a chip
"....................",
"..oooooooooooooooo..",
".orrrrrrrorrrrrrrro.",
".ordddddorddddddddo.",
".ordggddordGGdddddo.",
".ordddddordGGdddddo.",
".orddgddorddddddddo.",
".ordddddorddddddddo.",
".oddddddddddddddddo.",
"..oooooooooooooooo..",
"....................",
]

def save_all(outdir):
    mk(20,14,MUG_A,MUG).save(f'{outdir}/bowl-clean.png')
    mk(20,14,MUG_B,MUG).save(f'{outdir}/bowl-diner.png')
    mk(20,14,MUG_C,MUG).save(f'{outdir}/bowl-travel.png')
    mk(27,10,PAPER_B,PAP).save(f'{outdir}/paper-tractor.png')
    mk(27,10,PAPER_C,PAP).save(f'{outdir}/paper-notes.png')
    mk(20,11,TRAY_B,TRY).save(f'{outdir}/tray-compartments.png')

FILES = ['bowl-clean.png', 'bowl-diner.png', 'bowl-travel.png', 'paper-tractor.png', 'paper-notes.png', 'tray-compartments.png']

if __name__=='__main__':
    import os, sys, tempfile
    if len(sys.argv) > 1 and sys.argv[1] == '--check':
        bad = 0
        with tempfile.TemporaryDirectory() as tmp:
            save_all(tmp)
            for f in FILES:
                a = Image.open(os.path.join(tmp, f)).convert('RGBA')
                b = Image.open(os.path.join('public/rooms/bench/sprites', f)).convert('RGBA')
                ok = a.size == b.size and list(a.get_flattened_data()) == list(b.get_flattened_data())
                print(('OK   ' if ok else 'DIFF ') + f)
                bad += 0 if ok else 1
        sys.exit(1 if bad else 0)
    out = sys.argv[1] if len(sys.argv) > 1 else '/workspace/scratch/polish-art-6/desk_regen'
    os.makedirs(out, exist_ok=True)
    save_all(out)
