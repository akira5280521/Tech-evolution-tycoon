"""museum-32: native 32x32 UI title badge (shown at 32 css px beside the Museum title; test-locked at 32x32).
Hand-placed pixels, ground #0D0E20, gold temple front with a tiny chip block, warm TL key, cool BR rim. No text."""
from PIL import Image
BG=(13,14,32); INK=(11,13,20); G=[(110,74,30),(160,112,40),(204,156,58),(232,196,96),(246,224,150)]
N=[(22,24,52),(30,34,70),(42,46,88)]; RIM=(70,104,168); CH=(170,172,176)
def museum32(path):
    p=[[BG]*32 for _ in range(32)]
    def put(x,y,c):
        if 0<=x<32 and 0<=y<32: p[y][x]=c
    for y in range(4,10):                      # pediment
        w=(y-4)*2+3
        for x in range(16-w,16+w): put(x,y,G[3] if (x<16 and y<8) else G[2] if x<20 else G[1])
    put(15,7,N[1]); put(16,7,N[1]); put(15,8,CH); put(16,8,N[0])
    for x in range(4,28): put(x,10,G[3] if x<16 else G[2]); put(x,11,G[1])
    for y in range(12,24):
        for x in range(6,26): put(x,y,N[1] if (x+y)%2 else N[0])
    for cx in (6,11,19,24):
        for y in range(12,24):
            put(cx,y,G[4] if y<16 else G[3]); put(cx+1,y,G[2]); put(cx+2,y,G[1] if y>18 else G[2])
    for y in range(16,24): put(15,y,G[0]); put(16,y,G[0])
    for i,y in enumerate((24,26,28)):
        for x in range(3-i,29+i):
            put(x,y,G[3] if x<16 else G[2]); put(x,y+1,G[1] if x<16 else G[0])
    for y in range(4,31):                       # tinted outline + cool lower-right rim
        for x in range(32):
            if p[y][x]==BG and any(0<=x+a<32 and 0<=y+b<32 and p[y+b][x+a] not in (BG,INK,RIM) for a,b in((1,0),(-1,0),(0,1),(0,-1))):
                p[y][x]=RIM if (x>16 and y>20 and p[y-1][x-1] not in (BG,INK,RIM)) else INK
    im=Image.new('RGB',(32,32)); im.putdata([c for r in p for c in r]); im.save(path); return len(set(im.getdata()))
