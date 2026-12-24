"""Bench build-board missing-part chalk silhouettes, polish proposal (Dec 23, 2026).

PROPOSAL ART for review: redraws the six 11x8 chalk silhouettes on the 3F
bench build board (sil-cpu, sil-cooler, sil-ram, sil-gpu, sil-storage,
sil-psu) so each missing part reads by shape, keeping the dashed chalk
outline language and the same two chalk tones as the Dec 17, 2026 board
(scripts/art/bench_build_board.py). Hand-placed pixels only, binary alpha.

  cpu      square package, die in the middle, pin ticks on all four sides
  cooler   square fan frame with a solid hub and blade hints
  ram      long thin stick with chips and gold-finger ticks along the bottom
  gpu      card with the bracket down the left edge and a fan
  storage  drive box with a platter ring and the actuator arm
  psu      box with a round fan grille

Usage:
  python3 scripts/art/bench_build_silhouettes_polish.py <outdir>
  python3 scripts/art/bench_build_silhouettes_polish.py --check   (compares with public/)
"""
from PIL import Image
HI=(206,202,186,255); MID=(150,150,146,255)
ART={
'cpu':[
"...........",
"..##.##.#..",
"...........",
".##.....#..",
"..#.###.+..",
".##.###.#..",
"...........",
"..#.##..+.."],
'cooler':[
"...........",
".##.##.##..",
".........+.",
".#..+.+..+.",
".#.+###+.+.",
".#..+.+..+.",
"...........",
"..++.++.+.."],
'ram':[
"...........",
"...........",
"##.##.##.##",
"#.+.+.+.+..",
"#.........+",
".##.##.##.#",
"..+.+.+.+..",
"..........."],
'gpu':[
"#..........",
"#.##.##.##.",
"#..........",
"#..+###..+.",
"#........+.",
"#.+.+.+.+..",
"#..........",
"..........."],
'storage':[
"...........",
".##.##.##..",
".#.......+.",
".#..+++..+.",
".#..+.+....",
".#...+...+.",
".+.++.++.+.",
"..........."],
'psu':[
"...........",
".##.##.##..",
".#..+.+..+.",
".#.+...+...",
".#..+.+..+.",
".#.......+.",
".+.++.++.+.",
"..........."],
}
def build(k):
    im=Image.new('RGBA',(11,8),(0,0,0,0))
    for y,row in enumerate(ART[k]):
        assert len(row)==11,(k,y,row)
        for x,ch in enumerate(row):
            if ch=='#': im.putpixel((x,y),HI)
            elif ch=='+': im.putpixel((x,y),MID)
    return im
if __name__=='__main__':
    import os, sys
    if len(sys.argv) > 1 and sys.argv[1] == '--check':
        bad = 0
        for k in ART:
            a = build(k)
            b = Image.open(os.path.join('public/rooms/bench/sprites/build', f'sil-{k}.png')).convert('RGBA')
            ok = a.size == b.size and list(a.get_flattened_data()) == list(b.get_flattened_data())
            print(('OK   ' if ok else 'DIFF ') + f'sil-{k}.png')
            bad += 0 if ok else 1
        sys.exit(1 if bad else 0)
    out = sys.argv[1] if len(sys.argv) > 1 else '/workspace/scratch/polish-art-6/sil_regen'
    os.makedirs(out, exist_ok=True)
    for k in ART: build(k).save(os.path.join(out, f'sil-{k}.png'))
