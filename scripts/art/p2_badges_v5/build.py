"""p2-refined-badges-v5 scratch generator (Grok Game Dev, Dec 14 2026). Approved by Andrew Dec 14 2026; shipped under public/icons/ (see art/staging/p2-refined-badges-v5/README.md).
Refined materials (polysilicon, ofcopper, hpge) + badge emblems. cpukit v5 engine, hand-placed procedural pixels,
zlib.crc32 seeds only, so rebuilds are byte-identical."""
import sys, os, math, zlib
sys.path.insert(0, os.path.dirname(__file__))
from cpukit import Icon, R, BG

# Never overwrite the shipped icons (Dec 16, 2026): refuse an output folder
# under public/icons, and skip any path in scripts/art/v5_locked_icons.txt.
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from v5_lock import is_locked
_ICONS = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'public', 'icons'))
def out_dir(arg):
    out = os.path.realpath(arg)
    if out == _ICONS or out.startswith(_ICONS + os.sep):
        sys.exit('refusing to write into public/icons (%s): those are the shipped, locked icons; pass a folder outside public/' % arg)
    return out
def save_guarded(ic, path):
    if is_locked(path):
        print('locked, skipped', path); return None
    return ic.save(path)
R['polyrod']=[(30,32,42),(48,50,62),(70,72,86),(98,100,114),(136,138,152),(180,182,194)]
R['chunk']=[(60,66,86),(92,100,124),(130,138,162),(168,176,198),(206,212,228),(232,234,240)]
R['ofcu']=[(92,40,28),(140,66,40),(188,100,58),(224,140,86),(242,182,128),(250,212,170)]
R['frost']=[(140,160,184),(178,194,212),(208,220,232),(230,236,242)]
R['dewar']=[(16,30,56),(24,46,80),(36,66,108),(54,90,136),(84,120,164)]
R['rosegold']=[(96,48,46),(142,78,72),(186,112,100),(218,152,136),(238,190,172),(248,216,200)]
R['bronze']=[(70,40,24),(110,66,36),(150,96,54),(186,130,78),(214,166,112)]
R['plat']=[(70,80,100),(104,116,138),(142,154,174),(180,190,206),(212,220,232),(234,238,244)]
R['field']=[(18,22,44),(24,30,58),(32,40,74),(42,52,90)]

def fill(ic,f,bb,ramp,base=.5,gain=.6,m='fill',bev=True,band=.5):
    r=R[ramp]; n=len(r); x0,y0,x1,y1=bb
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            if not f(x,y): continue
            c=ic.q(r,base+gain*ic.key(x,y),x,y,band)
            if bev:
                i=r.index(c)
                if not f(x+1,y) or not f(x,y+1): c=r[max(0,i-2)]
                elif not f(x-1,y) or not f(x,y-1): c=r[min(n-1,i+2)]
            ic.put(x,y,c,m)
def inpoly(pts):
    def f(x,y):
        s=None
        for i in range(len(pts)):
            (ax,ay),(bx,by)=pts[i],pts[(i+1)%len(pts)]
            c=(bx-ax)*(y-ay)-(by-ay)*(x-ax)
            if c!=0:
                if s is None: s=c>0
                elif s!=(c>0): return False
        return True
    return f
class T:
    """integer transform so one drawing serves the full icon and the badge miniature"""
    def __init__(s,ox=0,oy=0,k=1.0): s.ox,s.oy,s.k=ox,oy,k
    def x(s,v): return s.ox+int(round(v*s.k))
    def y(s,v): return s.oy+int(round(v*s.k))
    def r(s,x0,y0,x1,y1): return (s.x(x0),s.y(y0),s.x(x1),s.y(y1))
    def p(s,pts): return [(s.x(a),s.y(b)) for a,b in pts]

# ---------------- refined materials ----------------
def draw_poly(ic,t,seed):
    ic.rect(*t.r(26,86,92,93),'char',.45,.5,'chuck')
    for (x0,y0,x1) ,tag in (((32,22,52),'rodA'),((58,34,78),'rodB')):
        ic.rect(*t.r(x0,y0,x1,85),'polyrod',.45,.6,tag,rad=max(1,int(2*t.k)))
        ic.grain(tag,'polyrod',seed+tag,3)
        ic.rect(*t.r(x0+2,y0+1,x1-2,y0+2),'polyrod',.85,.2,tag+'cap',bev=False)
    chunks=[((64,96),(70,78),(82,74),(88,96)),((80,96),(90,70),(102,80),(102,96)),((56,96),(60,86),(68,84),(70,96))]
    for i,c in enumerate(chunks):
        pts=t.p(c); xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
        fill(ic,inpoly(pts),(min(xs),min(ys),max(xs),max(ys)),'chunk',.55-.08*i,.6,'chunk%d'%i)
        mx=sum(xs)//len(xs)
        for y in range(min(ys),max(ys)+1):
            for x in range(mx,max(xs)+1):
                if inpoly(pts)(x,y) and ic.m[y][x]=='chunk%d'%i:
                    c0=ic.px[y][x]; j=R['chunk'].index(c0) if c0 in R['chunk'] else 2; ic.put(x,y,R['chunk'][max(0,j-1)],'chunk%d'%i)
def draw_ofcu(ic,t,seed):
    for x0,x1 in ((22,60),(64,102)):
        pts=t.p([(x0,94),(x0+3,77),(x1-3,77),(x1,94)]); xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
        fill(ic,inpoly(pts),(min(xs),min(ys),max(xs),max(ys)),'ofcu',.45,.6,'bar')
    pts=t.p([(42,75),(45,58),(79,58),(82,75)]); xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    fill(ic,inpoly(pts),(min(xs),min(ys),max(xs),max(ys)),'ofcu',.6,.6,'bar')
    ic.streak(t.x(22),t.y(56),t.x(102),t.y(94),'ofcu',int(14*t.k),max(2,int(4*t.k)),'bar')
    # wire spool on the top bar
    ic.rect(*t.r(50,26,54,55),'char',.5,.4,'flange'); ic.rect(*t.r(70,26,74,55),'char',.35,.4,'flange')
    ic.rect(*t.r(55,29,69,52),'ofcu',.55,.5,'wire')
    for y in range(t.y(30),t.y(52)+1,2): ic.rect(t.x(55),y,t.x(69),y,'ofcu',.2,.1,'wire',bev=False)
def draw_hpge(ic,t,seed):
    ic.rect(*t.r(32,66,94,100),'dewar',.5,.6,'dewar',rad=max(2,int(7*t.k)))
    ic.rect(*t.r(40,72,44,96),'dewar',.85,.2,'dspec',bev=False)
    ic.rect(*t.r(56,56,70,66),'silver',.5,.5,'neck')
    ic.rect(*t.r(42,53,84,57),'char',.45,.4,'flange')
    ic.rect(*t.r(48,20,78,52),'silver',.5,.6,'cap',rad=max(1,int(3*t.k)))
    # frost on the end-cap (dithered pale band)
    for y in range(t.y(20),t.y(31)+1):
        for x in range(t.x(48),t.x(78)+1):
            if ic.m[y][x]=='cap':
                v=.95-.04*(y-t.y(20))+.3*ic.key(x,y); ic.put(x,y,ic.q(R['frost'],v,x,y,.8),'frost')
    # cutaway window: the germanium crystal inside (symbolic)
    ic.rect(*t.r(54,34,72,50),'black',.15,.2,'win')
    ic.rect(*t.r(57,36,69,49),'ihs',.6,.6,'crystal',rad=1)
    ic.rect(*t.r(62,36,64,49),'ihs',.15,.1,'bore',bev=False)
def material(fn,seed):
    ic=Icon((22,20,104,100)); fn(ic,T(),seed); ic.finish(seed); return ic

# ---------------- badge family: octagonal plaque ----------------
def plaque(ic,metal):
    oct_=lambda c: (lambda x,y: 22<=x<=103 and 22<=y<=103 and (x-22)+(y-22)>=c and (103-x)+(y-22)>=c and (x-22)+(103-y)>=c and (103-x)+(103-y)>=c)
    outer=oct_(14); inner=lambda x,y: 27<=x<=98 and 27<=y<=98 and (x-27)+(y-27)>=12 and (98-x)+(y-27)>=12 and (x-27)+(98-y)>=12 and (98-x)+(98-y)>=12
    fill(ic,lambda x,y: outer(x,y) and not inner(x,y),(22,22,103,103),metal,.55,.7,'rim')
    fill(ic,inner,(27,27,98,98),'field',.45,.5,'field',bev=False)
    for x,y in ((27+12,28),(28,27+12)): pass
def bigcoin(ic,cx,cy,r):
    disk=lambda x,y:(x-cx)**2+(y-cy)**2<=r*r+r*.6
    fill(ic,disk,(cx-r,cy-r,cx+r,cy+r),'gold',.5,.8,'bigcoin')
    ring=lambda x,y: (r-4)**2<=(x-cx)**2+(y-cy)**2<=(r-3)**2+r*.6
    for y in range(cy-r,cy+r+1):
        for x in range(cx-r,cx+r+1):
            if ring(x,y): ic.put(x,y,R['gold'][1] if x+y>cx+cy else R['gold'][4],'cring')
    # embossed abstract chip (no text): square body + pin stubs
    ic.rect(cx-5,cy-5,cx+5,cy+5,'gold',.55,.5,'chip')
    for k in (-3,0,3):
        for (x,y) in ((cx+k,cy-7),(cx+k,cy+7),(cx-7,cy+k),(cx+7,cy+k)): ic.put(x,y,R['gold'][3],'pin')
def coins(ic,heights,x0=None):
    n=len(heights); w=8; gap=2; tot=n*w+(n-1)*gap; x0=x0 if x0 is not None else 63-tot//2
    for i,h in enumerate(heights):
        xs=x0+i*(w+gap)
        for k in range(h):
            yb=92-3*k
            for dx in range(w):
                x=xs+dx; lit=dx<2
                ic.put(x,yb-2,R['gold'][4 if lit else 3],'coin'); ic.put(x,yb-1,R['gold'][3 if lit else 2],'coin'); ic.put(x,yb,R['gold'][1 if dx<w-2 else 0],'coin')
        # top face highlight pixels
        top=92-3*(h-1)-2
        for dx in range(1,w-1): ic.put(xs+dx,top,R['gold'][4],'coin')
def life_badge(tier,seed):
    ic=Icon((22,22,103,103))
    metal=['bronze','silver','gold','rosegold','plat'][tier-1]
    plaque(ic,metal)
    bigcoin(ic,45,48,15)
    hs=[[5],[4,7],[4,6,8],[3,5,7,9],[3,5,7,9,10]][tier-1]
    n=len(hs); wd=n*10-2; coins(ic,hs,max(46,min(94-wd,74-wd//2)))
    ic.finish(seed); return ic
def refined_badge(fn,seed):
    ic=Icon((22,22,103,103)); plaque(ic,'silver')
    fn(ic,T(*{'draw_poly':(18,22),'draw_hpge':(19,21),'draw_ofcu':(17,17)}[fn.__name__],0.72),seed)
    ic.finish(seed); return ic

ALL=[('polysilicon',lambda: material(draw_poly,'polysilicon')),('ofcopper',lambda: material(draw_ofcu,'ofcopper')),('hpge',lambda: material(draw_hpge,'hpge'))]
ALL+=[('badge-life-%d'%i,(lambda i=i: life_badge(i,'life-%d'%i))) for i in range(1,6)]
ALL+=[('badge-made-polysilicon',lambda: refined_badge(draw_poly,'bpoly')),('badge-made-ofcopper',lambda: refined_badge(draw_ofcu,'bofcu')),('badge-made-hpge',lambda: refined_badge(draw_hpge,'bhpge'))]
if __name__=='__main__':
    if len(sys.argv)<2: sys.exit('usage: python3 %s <output dir outside public/> (writes the approved bytes; never point it at public/icons)' % os.path.basename(__file__))
    out=out_dir(sys.argv[1])
    os.makedirs(out,exist_ok=True)
    for n,f in ALL: k=save_guarded(f(),os.path.join(out,n+'.png')); print(n,k)
