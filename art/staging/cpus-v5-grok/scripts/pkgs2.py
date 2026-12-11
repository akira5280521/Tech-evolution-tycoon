"""Round-2 builders (Andrew's Dec 11 redo list): distinct modern IHS generations and stepped plain ceramics.
New code only; cpukit.py/pkgs.py are untouched so the 49 approved icons rebuild byte-identical."""
from cpukit import Icon, R, INK, BG
PXMM=87/45.0          # one scale for every IHS part: the tallest (LGA1700/1851/1366, 45 mm) fills 87 px
def place(w,h):
    x0=63-w//2; y0=63-h//2; return x0,y0,x0+w-1,y0+h-1
def bars(c,x,y,spec,ramp,lvl):
    """abstract laser-mark bars: (dx,dy,len) 2 px tall, on odd rows so they survive the 64 px downscale. No glyphs."""
    r=R[ramp]
    for dx,dy,ln in spec:
        yy=y+dy; yy+= (1-yy%2)
        for X in range(x+dx,x+dx+ln):
            for Y in (yy,yy+1):
                if c.m[Y][X] not in (None,'pin','tri','dot'): c.put(X,Y,r[lvl],'mark')
def dmatrix(c,x,y,n,ramp,lo,hi,seed):
    """abstract 2D-code patch: solid frame + regular checker inside (no stroke pattern that could read as a glyph)"""
    r=R[ramp]
    for j in range(n):
        for i in range(n):
            on=(i in(0,n-1) or j in(0,n-1)) or (i+j)%2==0
            c.put(x+i,y+j,r[lo] if on else r[hi],'dm')
def chamfer_in(x,y,x0,y0,x1,y1,b):
    return x0<=x<=x1 and y0<=y<=y1 and (x-x0)+(y-y0)>=b and (x1-x)+(y-y0)>=b and (x-x0)+(y1-y)>=b and (x1-x)+(y1-y)>=b
def paint(c,f,box,ramp,base,gain,m,band=.5):
    """fill shape f with lit ramp, TL edge +2 steps, BR edge -2 steps (stepped bevel)"""
    r=R[ramp]; n=len(r); x0,y0,x1,y1=box
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            if not f(x,y): continue
            col=c.q(r,base+gain*c.key(x,y),x,y,band); i=r.index(col)
            if not f(x+1,y) or not f(x,y+1): col=r[max(0,i-2)]
            elif not f(x-1,y) or not f(x,y-1): col=r[min(n-1,i+2)]
            c.put(x,y,col,m)
def ring(c,f,box,col,m='seam'):
    x0,y0,x1,y1=box
    pts=[(x,y) for y in range(y0,y1+1) for x in range(x0,x1+1) if f(x,y) and not (f(x-1,y) and f(x+1,y) and f(x,y-1) and f(x,y+1))]
    for x,y in pts: c.put(x,y,col,m)
def pads(c,pts,ramp='gold'):
    """exposed gold SMD/test pads: painted only on visible substrate (never on the IHS)"""
    r=R[ramp]
    for x,y,w,h in pts:
        for Y in range(y,y+h):
            for X in range(x,x+w):
                if c.m[Y][X] in ('sub','notch'): c.put(X,Y,r[3] if (X+Y)%3==0 else r[2],'pad')
# ------------------------------------------------------------------ Intel / AMD IHS
def ihs2(k,wmm,hmm,sub,ears,plat,notches=(),padspec=(),tri='BL',vent=False,mark=None,dm=None,amd=0,subbase=.45,ihsramp='ihs',platrad=3,wingcut=None):
    """ears: list of (v0,v1,depth_px) wing spans on BOTH sides (fractions of IHS height); amd>0 -> edge-to-edge plate
    with that chamfer (no ears). plat: (fw,fh) raised top as fraction of IHS core, or None."""
    w=int(round(wmm*PXMM)); h=int(round(hmm*PXMM)); x0,y0,x1,y1=place(w,h)
    c=Icon((x0,y0,x1,y1))
    c.rect(x0,y0,x1,y1,sub,subbase,.5,'sub',band=.6)
    for side,v,d in notches:          # socket key notches: dark recesses in the substrate edge (per real socket)
        if side in 'LR':
            yy=y0+int(v*(y1-y0)); xs=range(x0,x0+d) if side=='L' else range(x1-d+1,x1+1)
            for Y in range(yy,yy+4):
                for X in xs: c.put(X,Y,R[sub][0],'notch')
        else:
            xx=x0+int(v*(x1-x0)); ys=range(y0,y0+d) if side=='T' else range(y1-d+1,y1+1)
            for X in range(xx,xx+4):
                for Y in ys: c.put(X,Y,R[sub][0],'notch')
    if amd:
        ins=3; a0,b0,a1,b1=x0+ins,y0+ins,x1-ins,y1-ins
        f=lambda x,y: chamfer_in(x,y,a0,b0,a1,b1,amd)
        paint(c,f,(a0,b0,a1,b1),ihsramp,.30,.5,'ihs')                     # bevel band (darker family)
        g=lambda x,y: chamfer_in(x,y,a0+3,b0+3,a1-3,b1-3,max(1,amd-2))
        paint(c,g,(a0+3,b0+3,a1-3,b1-3),ihsramp,.70,.45,'plat')           # flat top
        top=(a0+3,b0+3,a1-3,b1-3)
    else:
        maxd=max([d for _,_,d in ears] or [0]); core=(x0+maxd+3,y0+3,x1-maxd-3,y1-3)
        def f(x,y):
            if core[0]<=x<=core[2] and core[1]<=y<=core[3]:
                if wingcut and ((x-core[0]<wingcut and (y-core[1]<wingcut or core[3]-y<wingcut)) or (core[2]-x<wingcut and (y-core[1]<wingcut or core[3]-y<wingcut))): return False
                return True
            for v0,v1,d in ears:
                ya=core[1]+v0*(core[3]-core[1]); yb=core[1]+v1*(core[3]-core[1])
                if ya<=y<=yb and core[0]-d<=x<=core[2]+d:
                    dd=core[0]-x if x<core[0] else x-core[2]
                    if min(y-ya,yb-y)>=dd-d+1 or dd<=0: return True   # chamfered wing ends
            return False
        box=(x0+1,y0+1,x1-1,y1-1)
        paint(c,f,box,ihsramp,.32,.5,'ihs')
        fw,fh=plat; pw=int((core[2]-core[0])*fw); ph=int((core[3]-core[1])*fh)
        if hmm<=wmm*1.05: ph=min(ph,int(pw*1.04))   # square packages keep a square raised top (photos)
        p0=(core[0]+core[2])//2-pw//2; q0=(core[1]+core[3])//2-ph//2
        top=(p0,q0,p0+pw,q0+ph)
        c.rect(*top,ihsramp,.70,.45,'plat',rad=platrad)
    c.streak(*top,ihsramp,(top[2]-top[0])//3,4,'plat')
    pads(c,[(x0+int(u*(x1-x0)),y0+int(v*(y1-y0)),pw,ph) for u,v,pw,ph in padspec])
    if vent:       # Socket 478 IHS vent pinhole, top-left corner of the lid
        vx,vy=top[0]+4,top[1]+4
        c.rect(vx-1,vy-1,vx+2,vy+2,'silver',.85,.1,'vent',bev=False); c.rect(vx,vy,vx+1,vy+1,'black',.0,.0,'vent',bev=False)
    if mark: bars(c,top[0]+mark[0],top[1]+mark[1],mark[2],ihsramp,1)
    if dm: dmatrix(c,top[0]+dm[0],top[1]+dm[1],dm[2],ihsramp,0,4,k)
    if tri=='BL': c.tri(x0+2,y1-2,5,'gold','BL')
    elif tri=='TL': c.tri(x0+2,y0+2,5,'gold','TL')
    elif tri=='TLI': c.tri(top[0]+2,top[1]+2,4,'gold','TL')
    c.geo=(x0,y0,x1,y1); return c
# ------------------------------------------------------------------ stepped plain ceramic
def cer2(k,mm,sub,lidramp=None,mark=(),index='cut',dot=None,blocks=(),edgebase=.22,facebase=.62):
    from pkgs import sq,span
    w=sq(mm); x0,x1=span(w); y0,y1=x0,x1
    c=Icon((x0,y0,x1,y1)); r=R[sub]; L=R[lidramp or sub]
    cut=6 if index=='cut' else 0
    c.rect(x0,y0,x1,y1,sub,edgebase,.5,'edge',band=.6,cut=cut)            # outer chamfered edge (dark step)
    b=4; c.rect(x0+b,y0+b,x1-b,y1-b,sub,edgebase+.18,.5,'step',band=.6,cut=max(0,cut-3))   # mid step
    s0=b+3                                                                # braze / cavity seam (1 px darkest)
    for x in range(x0+s0,x1-s0+1):
        c.put(x,y0+s0,r[0],'seam'); c.put(x,y1-s0,r[0],'seam')
    for y in range(y0+s0,y1-s0+1):
        c.put(x0+s0,y,r[0],'seam'); c.put(x1-s0,y,r[0],'seam')
    c.rect(x0+s0+1,y0+s0+1,x1-s0-1,y1-s0-1,lidramp or sub,facebase,.5,'face',band=.6)  # raised lid top, own bevel
    c.streak(x0+s0+1,y0+s0+1,x1-s0-1,y1-s0-1,lidramp or sub,int(.30*(w)),4,'face')
    fx0,fy0=x0+s0+1,y0+s0+1; fw=x1-x0-2*s0-2
    for dx,dy,ln in mark: bars(c,fx0+int(dx*fw),fy0+int(dy*fw),[(0,0,int(ln*fw)//2*2)],lidramp or sub,1 if facebase>.4 else 4)
    for dx,dy,bw,bh in blocks:
        X=fx0+int(dx*fw); Y=fy0+int(dy*fw); Y+=1-Y%2
        c.rect(X,Y,X+bw-1,Y+bh-1,lidramp or sub,.12 if facebase>.4 else .95,.1,'mark',bev=False)
    if index=='cut': c.tri(x0+1,y0+1,7,'gold','TL')
    elif index=='tri': c.tri(x0+2,y0+2,7,'gold','TL')
    if dot: c.dot(x0+int(dot[0]*w),y0+int(dot[1]*w),2,'cream',.85,.2,'dot')
    c.geo=(x0,y0,x1,y1); return c
