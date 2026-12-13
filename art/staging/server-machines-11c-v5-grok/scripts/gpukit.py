"""Shared v5 SotN GPU icon engine (SCRATCH, Grok Game Dev, Dec 10 2026). Pillow only, hand-placed procedural pixels.
128x128 on #0D0E20, art inside x18-110/y18-110, warm key top-left, cool bounce lower-right, 4x4 Bayer only at step
boundaries, tinted outlines, no text. Per-card specs live in specs.py."""
import math
from PIL import Image
BG=(13,14,32); SH=(7,8,20); INK=(11,13,24); INK2=(26,22,40)
BOUNCE=[(46,60,96),(74,98,140),(116,146,188)]
B4=[[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]]
R={ # 6-step hue-shifted ramps, cool shadow -> warm highlight
 'green':[(14,34,34),(22,52,42),(32,74,50),(48,98,58),(76,126,70),(124,160,96)],
 'dkgreen':[(12,26,30),(18,38,36),(26,54,44),(38,72,52),(60,96,64),(100,130,86)],
 'blue':[(14,22,52),(20,38,82),(30,58,112),(46,84,140),(76,116,164),(130,160,192)],
 'red':[(40,12,26),(78,18,30),(124,28,34),(170,44,38),(210,80,52),(240,138,96)],
 'black':[(14,14,24),(22,22,34),(32,32,46),(46,46,60),(66,64,78),(98,92,100)],
 'silver':[(56,60,80),(88,92,110),(126,128,142),(164,164,172),(200,198,194),(232,226,214)],
 'gun':[(20,22,32),(32,34,46),(48,50,64),(70,72,86),(100,100,112),(136,134,140)],
 'gold':[(104,70,26),(160,114,40),(212,170,68),(242,214,124)],
 'steel':[(62,66,88),(100,104,122),(144,148,160),(188,190,196),(226,226,226)],
 'chip':[(16,16,26),(28,28,40),(42,42,56),(62,60,74),(92,88,98)],
 'cer':[(70,64,72),(104,98,102),(146,140,138),(188,182,174)],
 'copper':[(84,38,30),(140,70,42),(194,112,66),(236,166,112)],
 'alu':[(40,44,62),(70,74,92),(108,112,126),(152,154,162),(196,194,190)],
 'orange':[(104,42,26),(156,70,24),(204,106,28),(232,140,36),(248,182,70),(252,218,140)],
 'yellow':[(120,84,20),(180,130,24),(226,176,40),(246,214,90)],
 'lime':[(40,80,20),(76,136,30),(124,196,52),(184,236,110)],
 'brown':[(46,30,22),(72,46,30),(102,68,40),(136,96,58),(170,130,84)],
 'beige':[(96,84,64),(134,120,92),(172,158,124),(206,194,160)],
 'vga':[(16,30,92),(28,54,150),(56,96,204),(120,156,232)],
 'white':[(120,120,130),(168,166,168),(206,202,196),(236,230,220)],
 'cyan':[(18,70,96),(30,130,160),(80,200,220),(170,236,240)],
 'purple':[(34,20,52),(56,30,84),(84,48,120),(120,80,156)],
 'olive':[(26,34,18),(40,52,24),(58,72,30),(80,94,38),(112,122,56),(150,156,86)],
 'brown':[(40,26,20),(62,42,28),(88,62,38),(116,86,52),(146,114,72),(180,148,100)],
 'pale':[(40,62,60),(62,90,84),(88,120,110),(116,148,134),(150,176,160),(190,206,188)],
 'dark':[(10,18,20),(14,48,50),(20,56,56),(28,66,62),(50,90,78),(80,114,96)],
 'lgreen':[(30,60,30),(48,90,40),(72,122,52),(102,150,66),(140,178,90),(186,206,128)],
 'blue2':[(16,24,60),(24,40,92),(36,62,124),(54,90,152),(86,122,176),(140,166,204)],
 'teal':[(12,40,44),(18,62,64),(30,90,88),(56,124,116),(96,160,148)],
}
def _snap():
    # v2: keep the mid steps of every ramp inside ONE 48-level colour family so big fills read as one macro region at 64 px
    for k,r in R.items():
        n=len(r); mids=[1,2,3] if n>=5 else [1,2]
        ref=r[2] if n>=5 else r[1]; band=[c//48 for c in ref]
        for i in mids:
            if i==(2 if n>=5 else 1): continue
            r[i]=tuple(max(b*48+(4 if i<mids[1] else 0),min(b*48+47-(0 if i<mids[1] else 2),v)) for v,b in zip(r[i],band))
_snap()
class Icon:
    def __init__(s, w, h, bracket='L', cy=64):
        s.px=[[BG]*128 for _ in range(128)]; s.m=[[None]*128 for _ in range(128)]
        s.br=bracket; bw=4 if bracket else 0
        tot=w+bw; x0=64-tot//2
        s.x0=x0+(bw if bracket=='L' else 0); s.x1=s.x0+w-1
        s.y0=cy-h//2-1; s.y1=s.y0+h-1
        s.W=w; s.H=h
    def put(s,x,y,c,m='x'):
        if 18<=x<=110 and 18<=y<=110: s.px[y][x]=c; s.m[y][x]=m
    def key(s,x,y):
        u=(x-s.x0)/max(1,s.x1-s.x0); v=(y-s.y0)/max(1,s.y1-s.y0); return 0.5-0.45*u-0.55*v
    def q(s,ramp,v,x,y,band=0.5):
        n=len(ramp); t=v*(n-1); b=(B4[y%4][x%4]+.5)/16-.5
        return ramp[max(0,min(n-1,int(math.floor(t+.5+b*band))))]
    def X(s,u): return int(round(s.x0+u*(s.W-1)))
    def Y(s,v): return int(round(s.y0+v*(s.H-1)))
    def fill(s,u0,v0,u1,v1,ramp,base=.5,gain=.6,m='fill',band=.5,cut=0):
        x0,y0,x1,y1=s.X(u0),s.Y(v0),s.X(u1),s.Y(v1); s.rect(x0,y0,x1,y1,ramp,base,gain,m,band,cut)
    def rect(s,x0,y0,x1,y1,ramp,base=.5,gain=.6,m='fill',band=.5,cut=0,edge=True):
        r=R[ramp] if isinstance(ramp,str) else ramp
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                if cut and min(x-x0,x1-x)+min(y-y0,y1-y)<cut: continue
                c=s.q(r,base+gain*s.key(x,y),x,y,band)
                if edge:
                    if y==y0 or x==x0: c=r[min(len(r)-1,r.index(s.q(r,base+gain*s.key(x,y),x,y,0))+1)]
                    if y==y1 or x==x1: c=r[0]
                s.put(x,y,c,m)
    def poly(s,pts,ramp,base=.5,gain=.6,m='fill'):
        r=R[ramp]; P=[(s.X(u),s.Y(v)) for u,v in pts]
        ys=[p[1] for p in P]; xs=[p[0] for p in P]
        for y in range(min(ys),max(ys)+1):
            for x in range(min(xs),max(xs)+1):
                ins=False
                for i in range(len(P)):
                    (a,b),(c,d)=P[i],P[(i+1)%len(P)]
                    if (b>y+.5)!=(d>y+.5) and x+.5<(c-a)*(y+.5-b)/(d-b)+a: ins=not ins
                if ins: s.put(x,y,s.q(r,base+gain*s.key(x,y),x,y),m)
    def traces(s,u0,v0,u1,v1,ramp,seed=1,step=1):
        r=R[ramp]; x0,y0,x1,y1=s.X(u0),s.Y(v0),s.X(u1),s.Y(v1)
        for y in range(y0+2,y1-1,3):
            h=(y*7919+seed*104729)%97
            if h%3==0: continue
            a=x0+2+h%9; b=x1-2-(h*13)%11
            for x in range(a,b):
                if s.m[y][x]=='pcb' and ((x*31+y*17+seed)%23)>2: s.put(x,y,r[3] if len(r)>4 else r[2],'trace')
    def chip(s,u0,v0,u1,v1,kind='chip',legs=True):
        x0,y0,x1,y1=s.X(u0),s.Y(v0),s.X(u1),s.Y(v1)
        plcc=kind=='plcc'; kind='chip' if plcc else kind; r=R[kind]
        if plcc:
            for y in range(y0+1,y1):
                if y%2==0: s.put(x0-1,y,R['steel'][2],'leg'); s.put(x1+1,y,R['steel'][1],'leg')
        if legs and x1-x0>3:
            for x in range(x0+1,x1):
                if x%2==0: s.put(x,y0-1,R['steel'][2],'leg'); s.put(x,y1+1,R['steel'][1],'leg')
        s.rect(x0,y0,x1,y1,r,.45,.4,'chip'); s._infam(x0,y0,x1,y1,r)
        if x1-x0>=4 and y1-y0>=4: s.put(x0+1,y0+1,r[-1],'chip')
    def _infam(s,x0,y0,x1,y1,r):
        """v2: package bevels use the darkest/lightest steps INSIDE the body's colour family (1 px bevel still reads,
        but the package stays one connected landmark at 64 px)."""
        f=lambda c:tuple(v//48 for v in c); body=f(r[2]); ins=[c for c in r if f(c)==body]
        lo,hi=min(ins,key=sum),max(ins,key=sum)
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                c=s.px[y][x]
                if c in r and f(c)!=body: s.px[y][x]=lo if sum(c)<sum(r[2]) else hi
    def dips(s,u0,v0,u1,v1,n,rows=1,kind='chip'):
        """v2: each row is one fused bank; chips split by 1 px seams in a darker step of the SAME colour family,
        so the bank reads as one bold landmark at 64 px instead of dissolving into specks."""
        w=(u1-u0)/n; h=(v1-v0)/rows; r=R[kind]
        for j in range(rows):
            ya,yb=s.Y(v0+j*h+h*.15),s.Y(v0+(j+1)*h-h*.15)
            xa,xb=s.X(u0),s.X(u1)
            if yb<ya: yb=ya
            s.rect(xa,ya,xb,yb,r,.45,.35,'chip'); s._infam(xa,ya,xb,yb,r)
            for i in range(1,n):
                x=s.X(u0+i*w)
                if xa<x<xb:
                    for y in range(ya+1,yb): s.put(x,y,r[1],'chip')
            for i in range(n):
                x=s.X(u0+i*w)+1
                if yb-ya>=3 and x<xb: s.put(x+ (1 if i==0 else 0),ya+1,r[3],'chip')
    def pcb(s,ramp='green',u0=0,v0=0,u1=1,v1=1,seed=1,cut=1):
        s.fill(u0,v0,u1,v1,ramp,.45,.5,'pcb',cut=cut); s.traces(u0,v0,u1,v1,ramp,seed)
    def fan(s,u,v,rr,n=9,blade='black',hub='black',ring='gun',emb=None,sweep=1.2,inner='alu',ringw=1.3,intake=0,solid=False):
        cx=s.X(u)+.5; cy=s.Y(v)+.5; r=rr; B=R[blade]; Rg=R[ring]
        if intake:
            for y in range(int(cy-r-intake-2),int(cy+r+intake+3)):
                for x in range(int(cx-r-intake-2),int(cx+r+intake+3)):
                    d=((x+.5-cx)**2+(y+.5-cy)**2)**.5
                    if r+ringw<d<=r+ringw+intake: s.put(x,y,INK2 if (x+.5-cx)+(y+.5-cy)<0 else R['gun'][1],'intake')
        for y in range(int(cy-r-2),int(cy+r+2)):
            for x in range(int(cx-r-2),int(cx+r+2)):
                dx,dy=x+.5-cx,y+.5-cy; d=math.hypot(dx,dy)
                if d>r+ringw: continue
                if d>r-.3:   # raised fan ring (lit top-left, dark lower-right)
                    a=-(dx+dy)/max(d,.1); c=Rg[-1] if a>.6 else Rg[-2] if a>-.2 else Rg[1] if a>-.7 else Rg[0]
                    s.put(x,y,c,'ring'); continue
                hr=max(1.8,r*.28)
                if d<=hr:
                    hv=.45-(dx+dy)/(hr*3); s.put(x,y,s.q(R[hub],hv,x,y,.4),'hub'); continue
                th=math.atan2(dy,dx); ph=th*n/(2*math.pi)-sweep*d/r; fr=ph-math.floor(ph)
                if solid:   # v2: whole disc in the blade ramp's mid family -> one clear fan landmark at 64 px
                    hi=len(B)-2
                    if fr<.6:
                        g=fr/.6; c=B[min(hi,3)] if (g<.25 and dx+dy<r*.5) else (B[1] if g>.8 else B[2])
                    else: c=B[1]
                    s.put(x,y,c,'blade'); continue
                if fr<.6:
                    g=fr/.6; vv=.22+.14*(1-g)+.3*s.key(x,y)-.08*d/r
                    if g<.2 and dx+dy<r*.4: vv+=.38
                    if g>.82: vv-=.3
                    s.put(x,y,s.q(B,vv,x,y,.5),'blade')
                else:
                    I=R[inner]; s.put(x,y,I[1] if y%2 else I[0],'gap')
        if emb:
            ix,iy=int(cx),int(cy); E=R[emb]
            for (gx,gy),i in {(0,-1):3,(-1,0):2,(0,0):2,(1,0):1,(0,1):0}.items(): s.put(ix+gx,iy+gy,E[min(i,len(E)-1)],'emb')
    def fins(s,u0,v0,u1,v1,ramp='alu',vert=True,pitch=2):
        x0,y0,x1,y1=s.X(u0),s.Y(v0),s.X(u1),s.Y(v1); r=R[ramp]
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                k=(x-x0) if vert else (y-y0)
                lit=k%pitch==0; vv=(.75 if lit else .25)+.5*s.key(x,y)
                s.put(x,y,s.q(r,vv,x,y,.3),'fin')
    def pipes(s,u0,u1,v0,v1,n,ramp='copper'):
        r=R[ramp]; x0,x1=s.X(u0),s.X(u1); step=(x1-x0)/max(1,n)
        for i in range(n):
            x=int(x0+i*step)
            for y in range(s.Y(v0),s.Y(v1)+1): s.put(x,y,r[3],'pipe'); s.put(x+1,y,r[1],'pipe')
    def bracket(s,ports=(),side=None,top=None,bot=None):
        side=side or s.br
        if not side: return
        st=R['steel']; y0=(top if top is not None else s.y0)-2; y1=(bot if bot is not None else s.y1)+6
        if side=='L': xa=s.x0-3; fl=range(s.x0-4,s.x0+1)
        else: xa=s.x1+2; fl=range(s.x1,s.x1+5)
        for x in fl: s.put(x,y0,st[4] if x<xa+2 else st[3],'bracket')
        for y in range(y0+1,y1):
            t=(y-y0)/max(1,y1-y0); hi,lo=(.85,.45) if side=='L' else (.5,.25)   # right-hand bracket sits on the shadow side
            s.put(xa,y,s.q(st,hi-.35*t,xa,y,.4),'bracket'); s.put(xa+1,y,s.q(st,lo-.2*t,xa+1,y,.4),'bracket')
        s.put(xa+(1 if side=='L' else 0),y1,st[1],'bracket')
        for kind,v0,v1 in ports:
            ya,yb=s.Y(v0),s.Y(v1); xs=range(xa+2,xa+5) if side=='L' else range(xa-3,xa)
            P={'vga':'vga','dvi':'white','hdmi':'black','dp':'black','db9':'steel','sv':'black','rca':'yellow','din':'black'}[kind]
            for y in range(ya,yb+1):
                for x in xs:
                    r=R[P]; c=r[-1] if y==ya else (r[0] if y==yb else r[len(r)//2])
                    if kind in('dvi','vga','db9') and (x+y)%2 and ya<y<yb and x==xs[1]: c=INK
                    s.put(x,y,c,'port')
    def fingers(s,bus,uoff=None,h=4):
        """gold edge connector under the PCB bottom; lengths in fractions of card length from mm figures."""
        L=s.L; sp=(s.W-1)/L; y=s.y1
        if y%2==0: y-=1   # v2: start on an odd row so the 3 mid-gold rows survive the 64 px nearest downscale as one bold strip
        if getattr(s,'lip',None):   # v2: PCB/backplate lip along the whole bottom edge (bold landmark, real on every card)
            lr=R[s.lip]
            top=lr[2] if tuple(v//48 for v in lr[2])==tuple(v//48 for v in lr[1]) else lr[1]
            for yy in range(s.y1-3,s.y1+1):
                for x in range(s.x0+2,s.x1):
                    s.put(x,yy,top if yy==s.y1-3 else lr[1],'lip')
        def seg(a,b):
            for x in range(int(a)-1,int(b)+2):
                yy=y-1
                while yy>y-8 and s.m[yy][x] is None: s.put(x,yy,R['dkgreen'][1 if x%3 else 2],'pcb'); yy-=1
            for x in range(int(a),int(b)+1):
                for k in range(h):
                    c=R['gold'][2 if x%2==0 else 1] if k<h-1 else R['gold'][0]
                    s.put(x,y+k,c,'gold')
        def fromb(mm): return s.x0+mm*sp if s.br!='R' else s.x1-mm*sp
        segs={'isa8':[(18,84)],'isa16':[(18,84),(90,136)],'vlb':[(18,84),(90,136),(140,200)],
              'pci':[(50,62),(64,130)],'agp':[(56,112),(114,128)],'pcie':[(42,53),(55,126)],
              's100':None,'apple':None}[bus]
        if getattr(s,'fsegs',None):
            for a,b in s.fsegs: seg(a,b)
            return
        if bus=='s100': seg(s.x0+s.W*.18,s.x0+s.W*.82); return
        if bus=='apple': seg(s.x1-s.W*.42,s.x1-s.W*.08); return
        for a,b in segs:
            A,B=fromb(a),fromb(b); seg(min(A,B),max(A,B))
    def plug(s,u,n=2,kind='black'):
        x=s.X(u)
        for i in range(n):
            for xx in range(x+i*5,x+i*5+4):
                t=next((yy for yy in range(s.y0-3,s.y1) if s.m[yy][xx] is not None),s.y0)
                s.put(xx,t-1,R[kind][3] if xx%2 else R[kind][2],'plug'); s.put(xx,t-2,R[kind][1],'plug')
    def finish(s,shadow=True):
        px,m=s.px,s.m; occ=lambda x,y: 0<=x<128 and 0<=y<128 and m[y][x] is not None
        ed=[]
        for y in range(128):
            for x in range(128):
                if m[y][x] is None: continue
                if not occ(x,y+1) or not occ(x+1,y): ed.append((x,y,INK2 if m[y][x] in('gold','leg') else INK))
                elif (not occ(x,y+2) and x>64) or (not occ(x+2,y) and y>60):
                    if m[y][x] not in ('gold','port','bracket','leg'): ed.append((x,y,BOUNCE[1] if (x+y)%5 else BOUNCE[2]))
                elif not occ(x,y-1) and x<80 and m[y][x] not in('gold','leg','bracket'):
                    c=px[y][x]; ed.append((x,y,tuple(min(250,int(v*1.25+28)) for v in c)))
        for x,y,c in ed: px[y][x]=c
        if shadow:
            pts=[(x,y) for y in range(128) for x in range(128) if m[y][x] is not None]
            for x,y in pts:
                if x+2<=112 and y+2<=112 and m[y+2][x+2] is None: px[y+2][x+2]=SH
        s.relight(); s.balance(); s.grain(); s.deaa()
    def grain(s,lo=50):
        """v2: if the palette is still short, add surface-grain specks (+/-5 in-family) on the most common materials."""
        from collections import Counter
        k=0
        while True:
            C=Counter(c for row in s.px for c in row if c not in (BG,SH))
            if len(C)+1>=48 or k>40: return
            mc=[c for c,_ in C.most_common()]; base=mc[k%min(10,len(mc))]; k+=1
            d=(3,-3,6,-6)[(k//10)%4]; v=tuple(max(8,min(240,x+d)) for x in base)
            if v in C or tuple(t//48 for t in v)!=tuple(t//48 for t in base): continue
            for y in range(19,110):
                for x in range(19,110):
                    if s.px[y][x]==base and (x*3+y*5+k)%7==0 and all(s.px[y+b][x+a] not in (BG,SH) for a,b in ((1,0),(-1,0),(0,1),(0,-1))): s.px[y][x]=v
    def deaa(s):
        """v2: zero AA rule - a rare edge colour that sits on the ground->neighbour blend line becomes tinted ink."""
        from collections import Counter
        C=Counter(c for row in s.px for c in row); g=BG
        for y in range(1,127):
            for x in range(1,127):
                p=s.px[y][x]
                if p in (BG,SH) or C[p]>12: continue
                nb=[s.px[y+b][x+a] for a,b in ((1,0),(-1,0),(0,1),(0,-1))]
                if not any(q in (BG,SH) for q in nb): continue
                for q in nb:
                    if q in (BG,SH): continue
                    v=[q[i]-g[i] for i in range(3)]; vv=sum(t*t for t in v)
                    if vv<1: continue
                    t=sum((p[i]-g[i])*v[i] for i in range(3))/vv
                    if .1<t<.9 and sum(abs(p[i]-(g[i]+t*v[i])) for i in range(3))<=6: s.px[y][x]=INK; break
    def relight(s):
        """v2: enforce the warm top-left key with whole ramp steps (no gradients): if the bottom-right quadrant
        out-shines the top-left, step BR mid colours one step down and TL mids one step up, staying inside each
        ramp's colour family so macro regions are not fragmented."""
        look={}
        for name,r in R.items():
            for i,c in enumerate(r): look.setdefault(c,(r,i))
        pts=[(x,y) for y in range(128) for x in range(128) if s.m[y][x] is not None]
        xs=[p[0] for p in pts]; ys=[p[1] for p in pts]; bx0,bx1,by0,by1=min(xs),max(xs),min(ys),max(ys)
        mx,my=(bx0+bx1)//2,(by0+by1)//2
        L=lambda c:.3*c[0]+.59*c[1]+.11*c[2]
        fam=lambda c:tuple(v//48 for v in c)
        for it in range(8):
            tl=[L(s.px[y][x]) for x,y in pts if x<=mx and y<=my]; br=[L(s.px[y][x]) for x,y in pts if x>=mx and y>=my]
            if sum(tl)/len(tl) > sum(br)/len(br)+5: return
            for x,y in pts:
                c=s.px[y][x]
                if c not in look: continue
                r,i=look[c]
                if x>=mx and y>=my and i>=2 and fam(r[i-1])==fam(c) and not (getattr(s,'noband',False) and (s.m[y][x]=='gold' or min(x-mx,y-my)<5 and (x+y+(x-mx)//2)%2)): s.px[y][x]=r[i-1]
                elif x<=mx and y<=my and 1<=i<len(r)-2 and fam(r[i+1])==fam(c): s.px[y][x]=r[i+1]
                elif it>=3 and not getattr(s,'noband',False) and x>=(mx+bx1)//2+it-3 and y>=my+it-3 and i>=1 and s.m[y][x] not in ('gold','port','led') \
                     and (it>=5 or (x+y)%2==0):   # each pass creeps 1 px; first passes are checkerboard -> dithered step edge
                    s.px[y][x]=r[i-1]   # stepped deep-shadow band on the far lower-right (shadow side), whole steps only
    def balance(s,lo=50,hi=62):
        from collections import Counter
        def cnt(): return Counter(c for row in s.px for c in row)
        C=cnt()
        while len(C)>hi:
            cs=[c for c in C if c not in (BG,SH)]; a=min(cs,key=lambda c:C[c])
            b=min((c for c in C if c!=a and c not in(BG,SH)),key=lambda c:sum((p-q)**2 for p,q in zip(a,c)))
            s.px=[[b if c==a else c for c in row] for row in s.px]; C=cnt()
        tries=0
        while len(C)<lo and tries<400:   # half-step dither: insert midtones where two ramp steps meet
            tries+=1; pairs=Counter()
            for y in range(19,110):
                for x in range(19,110):
                    a,b=s.px[y][x],s.px[y][x+1]
                    if a!=b and BG not in(a,b) and SH not in(a,b) and sum(abs(p-q) for p,q in zip(a,b))<(160 if tries<60 else 400): pairs[(a,b)]+=1
            if not pairs: break
            (a,b),_=pairs.most_common(tries)[-1]
            mid=tuple((p+q)//2 for p,q in zip(a,b)); j=0
            while mid in C and j<6: j+=1; mid=(min(250,mid[0]+2*j),mid[1]+j,min(250,mid[2]+3*j))
            if mid in C: continue
            for y in range(19,110):
                for x in range(19,110):
                    if s.px[y][x]==b and s.px[y][x-1]==a and B4[y%4][x%4]<8 and not any(s.px[y+dy][x+dx] in (BG,SH) for dx,dy in((1,0),(-1,0),(0,1),(0,-1))): s.px[y][x]=mid
            C=cnt()
    def save(s,path):
        im=Image.new('RGB',(128,128)); im.putdata([c if c!=(0,0,0) else INK for row in s.px for c in row])
        im.save(path); im.resize((1024,1024),Image.NEAREST).save(path.replace('.png','_8x.png'))
        return len(set(im.getdata()))
def card(L,Hmm,bracket='L',scale=None,maxw=90):
    w=min(maxw,round(40+0.17*L)) if scale is None else round(L*scale)
    h=max(22,round(w*Hmm/L)); c=Icon(w,h,bracket); c.L=L; return c
