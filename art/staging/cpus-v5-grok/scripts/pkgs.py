"""Package builders for the v5 CPU batch. Every geometry number comes from the real package size (mm) and the
reference photo layout noted in specs.py. Object spans x0..x1 with x0+x1=126 so the finished bbox centres on 64."""
from cpukit import Icon, R, INK
def span(n): x0=63-n//2; return x0, x0+n-1
def sq(mm):
    p=2*mm
    return int(round(min(87,p) if p>=72 else 72-(72-p)*.4))
def dip(k,pins=20,body='black',pin='spin',H=24,plen=5,lid=None,stripe=False,notch=True,dimples=(),plaque=None,seam=False,shoulder=False):
    x0,x1=span(87); tot=H+2*plen; y0=63-tot//2; yb0=y0+plen; yb1=yb0+H-1; y1=yb1+plen
    c=Icon((x0,y0,x1,y1))
    usable=x1-x0-6; pitch=4 if usable//pins>=4 else 3
    sp=pitch*(pins-1)+2; first=x0+3+(usable-sp)//2; first+=first%2
    pxe=first+sp-1
    c.comb(first,pxe,y0,yb0-1,pitch,2,pin,'T',first=first)
    c.comb(first,pxe,yb1+1,y1,pitch,2,pin,'B',first=first)
    c.rect(x0,yb0,x1,yb1,body,.48,.5,'body',band=.6)
    r=R[body]
    if shoulder:  # ceramic DIP: two-tone side shoulders (lighter bevel band along both long edges)
        for x in range(x0+1,x1):
            c.put(x,yb0+1,r[-2],'body'); c.put(x,yb1-1,r[1],'body')
    if seam:
        for x in range(x0+2,x1-1): c.put(x,(yb0+yb1)//2,r[1] if x%2 else r[2],'body')
    if notch:
        cy=(yb0+yb1)//2
        for y in range(cy-3,cy+4):
            for x in range(x0,x0+4):
                if (x-x0)**2+(y-cy)**2<=10: c.put(x,y,r[0] if y>cy-2 else INK,'notch')
    for u,rad in dimples:
        cx=x0+int(u*(x1-x0)); cy=(yb0+yb1)//2
        c.dot(cx,cy,rad,body,.18,.3,'dimple')
    if plaque:
        u0,u1=plaque; c.rect(x0+int(u0*(x1-x0)),yb0+4,x0+int(u1*(x1-x0)),yb1-4,'char',.25,.3,'plaque',bev=False)
    if lid:
        u,w,h,lr=lid; lw=int(w*(x1-x0)); lh=int(h*H); lx=x0+int(u*(x1-x0))-lw//2; ly=(yb0+yb1)//2-lh//2
        if stripe:
            cy=(yb0+yb1)//2
            for x in range(x0+5,lx):
                c.put(x,cy,R['gold'][3],'stripe'); c.put(x,cy+1,R['gold'][1],'stripe')
        c.rect(lx,ly,lx+lw-1,ly+lh-1,lr,.55,.6,'lid',band=.5)
        c.streak(lx,ly,lx+lw-1,ly+lh-1,lr,lw//3,3); c.streak(lx,ly,lx+lw-1,ly+lh-1,lr,lw//3+6,2)
    c.geo=(x0,yb0,x1,yb1); return c
def quad(k,mm,body='black',lead='spin',plen=6,bump=False,pitch=3,dot=True,die=None):
    n=sq(mm); x0,x1=span(n); y0,y1=x0,x1
    c=Icon((x0,y0,x1,y1)); b0,b1=x0+plen,x1-plen
    inn=b1-b0-6
    c.comb(b0+3,b1-3,y0,b0-1,pitch,2,lead,'T',first=b0+3+(b0+3)%2)
    c.comb(b0+3,b1-3,b1+1,y1,pitch,2,lead,'B',first=b0+3+(b0+3)%2)
    c.comb(x0,b0-1,b0+3,b1-3,pitch,2,lead,'L',first=b0+3+(b0+3)%2)
    c.comb(b1+1,x1,b0+3,b1-3,pitch,2,lead,'R',first=b0+3+(b0+3)%2)
    if bump:
        for (cx,cy) in ((x0,y0),(x1-8,y0),(x0,y1-8),(x1-8,y1-8)): c.rect(cx,cy,cx+8,cy+8,body,.4,.5,'bump',rad=3)
    c.rect(b0,b0,b1,b1,body,.5,.5,'body',band=.6)
    if dot: c.dot(b0+6,b0+6,2,body,.12,.2,'dimple')
    if die: c.rect(*die(b0,b1),'die',.5,.6,'die')
    c.geo=(b0,b0,b1,b1); return c
def pga(k,mm,sub='cergrey',lid=None,cut=0,frame=True,sink=None,tri='BL',hmm=None):
    w=sq(mm); h=sq(hmm) if hmm else w; x0,x1=span(w); y0=63-h//2; y1=y0+h-1
    c=Icon((x0,y0,x1,y1))
    c.rect(x0,y0,x1,y1,sub,.5,.55,'sub',band=.6,cut=cut)
    if not lid and not sink and frame:   # plain ceramic: darker chamfered edge band + lighter inner top so it reads as a framed plate, not a flat square
        c.rect(x0,y0,x1,y1,sub,.26,.5,'edge',band=.6,cut=cut)
        c.rect(x0+5,y0+5,x1-5,y1-5,sub,.62,.55,'sub',band=.6)
    if frame:   # ceramic step: seal-ring bevel inset 4 px (photo: the raised lid seat on every lidded/plain ceramic PGA)
        c.frame(x0+4,y0+4,x1-4,y1-4,sub,1 if (lid or sink) else 2)
    c.streak(x0,y0,x1,y1,sub,int(.25*(w+h)),5) if not lid and not sink else None
    if sink:
        sr,plate,pf=sink
        c.rect(x0+3,y0+3,x1-3,y1-3,sr,.10,.25,'sinkbase',band=.4)   # heatsink base plate between the pin fins (photo)
        for y in range(y0+3,y1-2):
            for x in range(x0+3,x1-2):
                if (x-x0-3)%4>=2 or (y-y0-3)%4>=2: continue
                c.put(x,y,c.q(R[sr],.55+.4*c.key(x,y),x,y,.3),'fin')
        pw=int(pf*w); px0=(x0+x1)//2-pw//2; py0=(y0+y1)//2-pw//2
        c.rect(px0,py0,px0+pw-1,py0+pw-1,plate,.5,.6,'plate')
    if lid:
        lr,f,rad=lid[:3]; lw=int(f*w); lh=int(f*h) if len(lid)<4 else int(lid[3]*h)
        lx=(x0+x1)//2-lw//2; ly=(y0+y1)//2-lh//2
        c.rect(lx-1,ly-1,lx+lw,ly+lh,'cerdk',.3,.2,'lidframe',rad=rad+1 if rad else 0)
        c.rect(lx,ly,lx+lw-1,ly+lh-1,lr,.55,.6,'lid',band=.5,rad=rad)
        c.streak(lx,ly,lx+lw-1,ly+lh-1,lr,lw//2,4); c.streak(lx,ly,lx+lw-1,ly+lh-1,lr,lw//2+8,2)
        c.lidbox=(lx,ly,lx+lw-1,ly+lh-1)
    ts=5 if (lid or sink) else 7
    if tri=='BL': c.tri(x0+2,y1-2,ts,'gold','BL')
    elif tri=='TL': c.tri(x0+2,y0+2,ts,'gold','TL')
    c.geo=(x0,y0,x1,y1); return c
def ihs_shape(kind,x0,y0,x1,y1):
    """returns inside(x,y) for the IHS outline"""
    w=x1-x0; h=y1-y0
    if kind=='ears':      # LGA775/115x/1200: square flange with side ears at mid-height and notched corners
        e=max(3,w//14)
        def f(x,y):
            core=x0+e<=x<=x1-e and y0<=y<=y1
            ear=x0<=x<=x1 and y0+h*.30<=y<=y1-h*.30
            return core or ear
        return f
    if kind=='ears1700':
        e=max(3,w//12)
        def f(x,y):
            core=x0+e<=x<=x1-e and y0<=y<=y1
            ear=x0<=x<=x1 and y0+h*.18<=y<=y1-h*.18
            return core or ear
        return f
    if kind=='ears1851':
        e=max(3,w//12)
        def f(x,y):
            core=x0+e<=x<=x1-e and y0<=y<=y1
            ear=x0<=x<=x1 and y0+h*.24<=y<=y1-h*.24
            dx=min(x-x0,x1-x); return core or (ear and (dx>=e or (y-y0-h*.24)>=e-dx-1 and (y1-h*.24-y)>=e-dx-1))
        return f
    if kind=='spider':    # AM5: square with 8 cut-outs, two per side
        cw=max(4,w//8); dp=max(4,w//9)
        def f(x,y):
            if not(x0<=x<=x1 and y0<=y<=y1): return False
            for a in (.22,.62):
                if y-y0<dp and x0+a*w<=x<=x0+a*w+cw*1.6: return False
                if y1-y<dp and x0+a*w<=x<=x0+a*w+cw*1.6: return False
                if x-x0<dp and y0+a*h<=y<=y0+a*h+cw*1.6: return False
                if x1-x<dp and y0+a*h<=y<=y0+a*h+cw*1.6: return False
            return True
        return f
    return lambda x,y: x0<=x<=x1 and y0<=y<=y1
def lga(k,wmm,hmm,sub='green',ihs='ears',inset=.09,plat=.70,rad=0,caps=(),notch=True,tri='BL',frame=None,ihsramp='ihs'):
    w=sq(wmm) if wmm>=hmm else int(round(sq(hmm)*wmm/hmm)); h=sq(hmm) if hmm>=wmm else int(round(sq(wmm)*hmm/wmm))
    if frame: w,h=87,int(87*hmm/wmm)
    x0,x1=span(w); y0=63-h//2; y1=y0+h-1
    c=Icon((x0,y0,x1,y1))
    if frame:
        c.rect(x0,y0,x1,y1,frame,.55,.5,'frame',rad=3)
        fx=int(w*.06); fy=int(h*.06); x0,y0,x1,y1=x0+fx,y0+fy,x1-fx,y1-fy
        for yy in range(y0+h//3,y1-h//3):   # carrier windows (photo: open slots in the orange frame left/right)
            for xx in (x0-fx+2,x0-fx+3,x1+fx-3,x1+fx-2): c.put(xx,yy,R[frame][0],'frame')
    c.rect(x0,y0,x1,y1,sub,.45,.5,'sub',band=.6,rad=1 if rad else 0)
    if notch:
        for (ny,side) in ((int(y0+.30*(y1-y0)),0),(int(y0+.30*(y1-y0)),1)):
            xs=range(x0,x0+3) if side==0 else range(x1-2,x1+1)
            for yy in range(ny,ny+4):
                for xx in xs: c.px[yy][xx]=R[sub][0]; c.m[yy][xx]='notch'
    for (u0,v0,u1,v1,n,vert) in caps:   # SMD capacitor rows (gold-end caps on the substrate)
        for i in range(n):
            if vert: cx=x0+int(u0*(x1-x0)); cy=y0+int(v0*(y1-y0))+i*3
            else: cx=x0+int(u0*(x1-x0))+i*3; cy=y0+int(v0*(y1-y0))
            c.rect(cx,cy,cx+(1 if not vert else 1),cy+(1 if vert else 1),'cap',.6,.3,'cap',bev=False)
    ix=int(inset*w); iy=int(inset*h)
    a0,b0,a1,b1=x0+ix,y0+iy,x1-ix,y1-iy
    f=ihs_shape(ihs,a0,b0,a1,b1); r=R[ihsramp]
    for y in range(b0,b1+1):
        for x in range(a0,a1+1):
            if not f(x,y): continue
            if rad and not c.inside(x,y,a0,b0,a1,b1,rad): continue
            v=.42+.5*c.key(x,y); col=c.q(r,v,x,y,.5)
            if not f(x-1,y) or not f(x,y-1): col=r[4]
            if not f(x+1,y) or not f(x,y+1): col=r[0]
            c.put(x,y,col,'ihs')
    pw=int((a1-a0)*plat); ph=int((b1-b0)*plat)
    p0=(a0+a1)//2-pw//2; q0=(b0+b1)//2-ph//2
    c.rect(p0,q0,p0+pw,q0+ph,ihsramp,.66,.5,'plat',rad=3 if rad or ihs in('ears','ears1700','ears1851') else 0)
    c.streak(p0,q0,p0+pw,q0+ph,ihsramp,pw//3,4,'plat')
    if tri=='BL': c.tri(x0+2,y1-2,5,'gold','BL')
    elif tri=='TL': c.tri(x0+2,y0+2,5,'gold','TL')
    c.geo=(x0,y0,x1,y1); c.ihsbox=(p0,q0,p0+pw,q0+ph); return c
def board(k,hmm_ratio=.45,pcb='pcb',fingers=((.04,.46),(.52,.96))):
    x0,x1=span(87); h=int(87*hmm_ratio); y0=63-h//2; y1=y0+h-1
    c=Icon((x0,y0,x1,y1)); fy=y1-5
    c.rect(x0,y0,x1,fy,pcb,.45,.5,'pcb',band=.6)
    for y in range(y0+3,fy-2,3):     # traces in-family
        for x in range(x0+3,x1-3):
            if (x*31+y*17)%11>3 and (y*7+k.__len__())%3: 
                if c.m[y][x]=='pcb': c.put(x,y,R[pcb][3],'pcb')
    for a,b in fingers:
        xa=x0+int(a*(x1-x0)); xb=x0+int(b*(x1-x0))
        for x in range(xa,xb+1):
            for y in range(fy+1,y1+1):
                col=R['gold'][2 if x%2==0 else 1] if y<y1 else R['gold'][0]
                c.put(x,y,col,'gold')
    c.geo=(x0,y0,x1,fy); return c
