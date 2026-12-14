"""v5 SotN CPU icon engine (Grok Game Dev, Dec 11 2026; copy used by the approved P2 batch, Dec 14 2026). Pillow only, hand-placed procedural pixels.
128x128 on #0D0E20, art inside x18-110/y18-110, warm key top-left, cool bounce lower-right (ink | slab | blue rim | ink
edge copied from the c-68030 reference), 4x4 Bayer only at step boundaries, tinted outlines, no text.
All noise is seeded with zlib.crc32 (never hash()) so rebuilds are byte-identical."""
import math, zlib
from collections import Counter
from PIL import Image
BG=(13,14,32); SH=(7,8,20); INK=(11,13,20); SLAB=(26,32,48); RIM=[(70,104,168),(120,170,230)]
B4=[[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]]
R={
 'black':[(18,18,28),(28,28,40),(40,40,54),(56,56,70),(82,80,94),(116,110,118)],
 'char':[(30,30,40),(46,46,58),(64,64,76),(86,84,96),(116,112,120)],
 'cergrey':[(70,66,76),(100,96,104),(130,126,130),(158,154,154),(186,182,176),(212,206,196)],
 'cerlil':[(70,58,86),(98,84,112),(126,110,136),(150,134,156),(176,162,178),(204,192,200)],
 'cerpur':[(44,30,64),(64,46,90),(86,64,114),(108,86,134),(136,114,156),(170,150,180)],
 'cerdk':[(30,28,38),(46,44,54),(62,60,70),(80,78,86),(104,100,106)],
 'cream':[(110,96,100),(137,123,120),(164,150,140),(188,175,160),(212,200,180),(234,224,204)],
 'gold':[(104,70,26),(150,104,36),(196,148,52),(226,184,84),(244,218,140)],
 'gpin':[(110,78,30),(170,124,44),(214,170,70),(240,206,120)],
 'spin':[(70,74,90),(112,116,130),(156,158,168),(200,200,204),(232,230,226)],
 'silver':[(64,68,84),(98,102,116),(132,134,146),(162,162,170),(190,188,190),(222,218,212)],
 'ihs':[(76,78,92),(110,112,124),(140,140,150),(166,164,170),(194,190,190),(226,220,212)],
 'green':[(14,40,30),(22,62,40),(34,86,50),(50,110,60),(80,140,78),(124,170,104)],
 'dkgreen':[(10,30,28),(16,46,38),(24,64,48),(36,84,58),(60,108,72)],
 'olive':[(36,48,24),(56,72,30),(78,96,38),(104,122,52),(138,150,74)],
 'teal':[(10,40,48),(16,60,66),(24,82,86),(40,106,104),(70,134,126),(110,162,150)],
 'blueteal':[(12,34,60),(18,52,84),(28,74,108),(44,98,130),(74,126,152)],
 'navy':[(16,18,44),(26,28,64),(38,40,86),(54,56,108),(80,80,132)],
 'brown':[(46,30,22),(70,46,30),(98,66,40),(126,90,56),(160,120,80)],
 'orange':[(110,50,14),(160,84,18),(206,124,28),(234,162,46),(248,200,100)],
 'blue':[(14,26,70),(22,44,110),(36,70,150),(60,104,186),(110,150,214)],
 'die':[(20,30,70),(30,48,104),(46,74,140),(72,104,168),(120,150,196)],
 'diebr':[(60,36,26),(92,56,36),(126,82,50),(160,112,70),(196,150,104)],
 'rubber':[(22,22,28),(34,34,42),(48,48,58),(66,66,76)],
 'cap':[(90,60,30),(140,96,46),(186,136,70),(220,180,110)],
 'lgreen2':[(20,56,30),(30,84,40),(44,110,50),(64,136,62),(96,164,84),(140,190,116)],
 'pcb':[(14,44,32),(20,66,42),(30,90,54),(46,114,64),(76,142,82)],
}
def fam(c): return tuple(v//48 for v in c)
class Icon:
    def __init__(s,box):
        s.px=[[BG]*128 for _ in range(128)]; s.m=[[None]*128 for _ in range(128)]; s.box=box
    def put(s,x,y,c,m='x'):
        if 18<=x<=110 and 18<=y<=110: s.px[y][x]=c; s.m[y][x]=m
    def key(s,x,y):
        x0,y0,x1,y1=s.box; u=(x-x0)/max(1,x1-x0); v=(y-y0)/max(1,y1-y0); return 0.5-0.5*u-0.5*v
    def q(s,r,v,x,y,band=.5):
        n=len(r); t=v*(n-1); b=(B4[y%4][x%4]+.5)/16-.5
        return r[max(0,min(n-1,int(math.floor(t+.5+b*band))))]
    def inside(s,x,y,x0,y0,x1,y1,rad):
        if rad<=0: return True
        cx=min(max(x,x0+rad),x1-rad); cy=min(max(y,y0+rad),y1-rad)
        return (x-cx)**2+(y-cy)**2<=rad*rad+rad*.6
    def rect(s,x0,y0,x1,y1,ramp,base=.5,gain=.6,m='fill',band=.5,rad=0,bev=True,cut=0):
        r=R[ramp] if isinstance(ramp,str) else ramp; n=len(r)
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                if not s.inside(x,y,x0,y0,x1,y1,rad): continue
                if cut and (x-x0)+(y-y0)<cut: continue
                c=s.q(r,base+gain*s.key(x,y),x,y,band)
                if bev:
                    i=r.index(c)
                    edgeTL=(y==y0 or x==x0 or not s.inside(x-1,y-1,x0,y0,x1,y1,rad) or (cut and (x-x0)+(y-y0)<cut+1))
                    edgeBR=(y==y1 or x==x1 or not s.inside(x+1,y+1,x0,y0,x1,y1,rad))
                    if edgeBR: c=r[max(0,i-2)]
                    elif edgeTL: c=r[min(n-1,i+2)]
                s.put(x,y,c,m)
    def frame(s,x0,y0,x1,y1,ramp,w=1,rad=0):
        r=R[ramp]
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                if not s.inside(x,y,x0,y0,x1,y1,rad): continue
                if s.inside(x,y,x0+w,y0+w,x1-w,y1-w,max(0,rad-w)) and x0+w<=x<=x1-w and y0+w<=y<=y1-w: continue
                br=(x-x0)+(y-y0)>(x1-x0+y1-y0)/2
                s.put(x,y,r[0] if br else r[1],'frame')
    def streak(s,x0,y0,x1,y1,ramp,k0,w,mtag=None,step=1):
        """diagonal specular band (as on the c-68030 gold lid): pixels with k0<=x+y-(x0+y0)<k0+w get +step"""
        r=R[ramp]
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                d=(x-x0)+(y-y0)
                if k0<=d<k0+w and s.px[y][x] in r and (mtag is None or s.m[y][x]==mtag):
                    i=r.index(s.px[y][x]); s.px[y][x]=r[min(len(r)-1,i+step)]
    def comb(s,x0,x1,y0,y1,pitch,pw,ramp,side,base=3,first=None):
        """pin row with a solid lead-frame shoulder (base rows next to the body) so the row stays one landmark at 64 px.
        side: 'T','B' (pins run in x) or 'L','R' (pins run in y)."""
        r=R[ramp]; n=len(r)
        if side in 'TB':
            st=first if first is not None else x0
            for x in range(x0,x1+1):
                pin=((x-st)%pitch)<pw
                for y in range(y0,y1+1):
                    d=(y1-y) if side=='T' else (y-y0)   # distance from body
                    if d<base: s.put(x,y,r[2],'pinbase')
                    elif pin:
                        lit=((x-st)%pitch)==0
                        v=.62+.35*s.key(x,y)+(.2 if lit else 0)-(.12 if side=='B' else 0)
                        s.put(x,y,s.q(r,v,x,y,.3),'pin')
        else:
            st=first if first is not None else y0
            for y in range(y0,y1+1):
                pin=((y-st)%pitch)<pw
                for x in range(x0,x1+1):
                    d=(x1-x) if side=='L' else (x-x0)
                    if d<base: s.put(x,y,r[2],'pinbase')
                    elif pin:
                        lit=((y-st)%pitch)==0
                        v=.62+.35*s.key(x,y)+(.2 if lit else 0)-(.12 if side=='R' else 0)
                        s.put(x,y,s.q(r,v,x,y,.3),'pin')
    def dot(s,cx,cy,rad,ramp,base=.4,gain=.5,m='dot',bev=True):
        s.rect(int(cx-rad),int(cy-rad),int(cx+rad),int(cy+rad),ramp,base,gain,m,rad=rad,bev=bev)
    def tri(s,x0,y0,size,ramp,corner='BL'):
        r=R[ramp]
        for i in range(size):
            for j in range(size-i):
                x,y={'BL':(x0+j,y0-i),'TL':(x0+j,y0+i),'BR':(x0-j,y0-i),'TR':(x0-j,y0+i)}[corner]
                s.put(x,y,r[3] if (i+j)<2 else (r[1] if i+j==size-1 else r[2]),'tri')
    def marks(s,x0,y0,blocks,ramp,lvl=0):
        """tiny abstract die-mark blocks (no glyphs): list of (dx,dy,w,h)"""
        r=R[ramp]
        for dx,dy,w,h in blocks:
            for y in range(y0+dy,y0+dy+h):
                for x in range(x0+dx,x0+dx+w): s.put(x,y,r[lvl],'mark')
    def grain(s,tag,ramp,seed,dens=9):
        r=R[ramp]
        for y in range(19,110):
            for x in range(19,110):
                if s.m[y][x]==tag and s.px[y][x] in r and zlib.crc32(f"{seed}:{x}:{y}".encode())%dens==0:
                    i=r.index(s.px[y][x]); j=i+1 if (x+y)%2 else i-1
                    if 0<=j<len(r) and fam(r[j])==fam(r[i]): s.px[y][x]=r[j]
    # ---------- finish ----------
    def finish(s,seed):
        obj=[[s.px[y][x]!=BG for x in range(128)] for y in range(128)]
        O=lambda x,y: 0<=x<128 and 0<=y<128 and obj[y][x]
        # outline ink TL/side, thickness band (slab + blue rim + ink) on BR, then drop shadow
        add={}
        for y in range(1,127):
            for x in range(1,127):
                if obj[y][x]: continue
                if O(x-1,y) or O(x,y-1) or O(x+1,y) or O(x,y+1): add[(x,y)]=INK
        for (x,y),c in add.items(): s.put(x,y,c,'ink')
        obj2=[[s.px[y][x]!=BG for x in range(128)] for y in range(128)]
        O2=lambda x,y: 0<=x<128 and 0<=y<128 and obj2[y][x]
        band={}
        for y in range(1,127):
            for x in range(1,127):
                if obj2[y][x]: continue
                if (O2(x-1,y) and s.m[y][x-1]=='ink' and s.m[y][x-2]!='pin') or (O2(x,y-1) and s.m[y-1][x]=='ink' and s.m[y-2][x]!='pin'):
                    band[(x,y)]=1
        for (x,y) in band: s.put(x,y,SLAB,'slab')
        obj3=[[s.px[y][x]!=BG for x in range(128)] for y in range(128)]
        rim={}
        for y in range(1,127):
            for x in range(1,127):
                if obj3[y][x]: continue
                if (obj3[y][x-1] and s.m[y][x-1]=='slab') or (obj3[y-1][x] and s.m[y-1][x]=='slab'):
                    rim[(x,y)]=RIM[1] if (x+y)%3==0 else RIM[0]
        for (x,y),c in rim.items(): s.put(x,y,c,'rim')
        obj4=[[s.px[y][x]!=BG for x in range(128)] for y in range(128)]
        ink2={}
        for y in range(1,127):
            for x in range(1,127):
                if obj4[y][x]: continue
                if (obj4[y][x-1] and s.m[y][x-1]=='rim') or (obj4[y-1][x] and s.m[y-1][x]=='rim'): ink2[(x,y)]=INK
        for (x,y),c in ink2.items(): s.put(x,y,c,'ink')
        # rim pixels on a corner with nothing behind would float: keep only those touching the slab
        obj5=[[s.px[y][x]!=BG for x in range(128)] for y in range(128)]
        for y in range(1,127):
            for x in range(1,127):
                if not obj5[y][x] and (obj5[y-2][x-2] if y>=2 and x>=2 else False) and 18<=x<=110 and 18<=y<=110: s.px[y][x]=SH
        s.balance(seed)
    def cnt(s): return Counter(c for row in s.px for c in row)
    def interior(s,x,y):
        return all(s.px[y+dy][x+dx] not in (BG,SH,INK,SLAB,RIM[0],RIM[1]) for dx in (-1,0,1) for dy in (-1,0,1))
    def balance(s,seed,lo=50,hi=62):
        C=s.cnt(); prot={BG,SH,INK,SLAB,RIM[0],RIM[1]}
        while len(C)>hi:
            a=min((c for c in C if c not in prot),key=lambda c:C[c])
            b=min((c for c in C if c!=a and c not in(BG,SH)),key=lambda c:sum((p-q)**2 for p,q in zip(a,c)))
            s.px=[[b if c==a else c for c in row] for row in s.px]; C=s.cnt()
        tries=0
        D=[(4,3,5),(-4,-3,-4),(6,4,2),(-3,-5,-2),(2,6,6),(-6,-2,-5),(8,6,4),(-8,-6,-6),(3,-3,6),(-5,4,-3),(10,8,6),(-10,-8,-8)]
        while len(C)<lo and tries<600:
            tries+=1
            cands=[c for c,_ in C.most_common() if c not in prot and c!=INK]
            base=cands[(tries-1)%min(len(cands),40)]
            ok=None
            for d in D[(tries//12)%len(D):]+D:
                v=tuple(max(1,min(238,a+b)) for a,b in zip(base,d))
                if v not in C and fam(v)==fam(base): ok=v; break
            if ok is None: continue
            pts=[(x,y) for y in range(20,109) for x in range(20,109) if s.px[y][x]==base and s.interior(x,y)]
            pts=[p for p in pts if zlib.crc32(f"{seed}:{tries}:{p[0]}:{p[1]}".encode())%5==0][:40]
            if len(pts)<2: continue
            for x,y in pts: s.px[y][x]=ok
            C=s.cnt()
    def save(s,path):
        im=Image.new('RGB',(128,128)); im.putdata([c for row in s.px for c in row]); im.save(path); return len(set(im.getdata()))
