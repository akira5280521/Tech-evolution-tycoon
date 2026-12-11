"""v5 SotN motherboard/system icon engine (SCRATCH, Grok Game Dev, Dec 11 2026). Builds on cpukit (same edge,
key light, Bayer and balance passes). Items are placed in board-fraction coords (u,v,w,h) and mapped through an
optional 90-degree turn so each board keeps its photo orientation. Seeds: zlib.crc32 only. No text anywhere."""
import zlib
import cpukit as K
from cpukit import Icon, R
R.update({
 'kelly':[(14,48,30),(22,74,40),(34,102,50),(52,128,62),(86,156,84),(132,184,112)],
 'forest':[(10,34,26),(16,52,34),(24,72,42),(36,92,52),(62,116,70),(100,142,92)],
 'emer':[(8,30,30),(12,46,42),(18,64,54),(28,84,66),(50,108,84),(88,136,108)],
 'phen':[(54,36,20),(82,56,28),(110,78,38),(138,102,52),(166,132,76),(196,166,110)],
 'ochre':[(88,62,18),(128,92,24),(164,122,34),(194,152,50),(220,184,84),(240,212,128)],
 'pblue':[(12,28,70),(18,44,104),(28,64,138),(44,88,166),(76,122,190),(124,160,212)],
 'pnavy':[(10,16,40),(16,26,62),(24,38,86),(36,54,110),(60,80,134),(96,112,160)],
 'pblack':[(14,14,20),(22,22,30),(32,32,42),(46,46,58),(66,66,80),(96,96,108)],
 'pmaroon':[(36,12,18),(56,18,26),(78,26,34),(102,38,44),(132,60,62),(164,96,90)],
 'pwhite':[(110,114,124),(146,150,158),(176,178,184),(204,204,206),(226,224,220),(242,238,232)],
 'pteal':[(10,40,46),(16,60,66),(24,82,88),(38,106,108),(66,134,130),(108,164,152)],
 'slotw':[(120,112,104),(158,150,140),(192,186,174),(218,212,200),(238,232,220)],
 'slotk':[(16,16,24),(26,26,36),(40,40,52),(60,58,70),(86,84,94)],
 'slotbr':[(52,30,18),(80,48,26),(110,70,36),(140,96,52),(170,128,80)],
 'slotbl':[(14,26,74),(22,44,116),(36,72,160),(66,108,200),(118,150,224)],
 'sloty':[(124,90,10),(178,134,16),(222,180,30),(244,212,70),(250,234,140)],
 'sloto':[(118,50,12),(170,84,16),(214,120,24),(238,158,48),(250,196,110)],
 'slotr':[(74,14,18),(120,22,26),(168,36,34),(206,62,48),(234,108,86)],
 'slotg':[(52,56,66),(80,84,96),(112,116,126),(146,148,156),(180,180,184)],
 'slotp':[(40,22,66),(64,34,104),(96,54,146),(132,86,184),(172,132,212)],
 'hsalu':[(56,60,78),(88,92,108),(124,126,140),(160,160,170),(196,194,194),(226,222,214)],
 'hsgold':[(96,64,20),(140,98,30),(184,138,44),(216,176,72),(240,212,124)],
 'hscu':[(80,36,26),(126,62,38),(174,98,58),(214,140,90),(240,186,140)],
 'hsblue':[(14,30,76),(24,52,120),(40,84,166),(74,124,204),(128,170,228)],
 'hsblk':[(18,18,26),(28,28,38),(42,42,54),(62,62,76),(92,92,104),(130,128,136)],
 'hsred':[(70,14,20),(116,22,28),(162,36,36),(200,64,52),(230,112,90)],
 'hsorg':[(110,46,10),(164,80,14),(210,116,22),(236,154,46),(250,196,110)],
 'hspur':[(34,22,60),(56,34,96),(86,54,138),(124,90,178),(170,140,210)],
 'hswht':[(120,124,134),(156,160,168),(188,190,194),(214,214,214),(234,232,226)],
 'chip':[(16,16,24),(26,26,36),(38,38,50),(54,54,68),(78,76,90)],
 'cer':[(96,70,40),(140,104,56),(186,146,80),(220,184,112),(240,214,150)],
 'cerp':[(60,40,80),(88,62,108),(118,90,136),(150,122,162),(182,158,190)],
 'zif':[(132,122,108),(170,160,144),(204,196,180),(226,220,206),(240,236,226)],
 'cream':[(116,104,84),(152,140,116),(186,174,148),(212,202,178),(232,224,204),(244,238,222)],
 'beige':[(100,88,66),(136,122,94),(170,156,124),(198,186,154),(222,212,184),(238,230,208)],
 'platin':[(104,104,104),(140,138,136),(172,170,166),(198,196,190),(222,220,212),(238,236,230)],
 'grey':[(60,62,70),(88,90,98),(118,120,128),(148,150,156),(178,178,182),(208,206,204)],
 'case_k':[(14,14,20),(22,22,30),(32,32,42),(46,46,58),(68,66,80),(100,98,108)],
 'bondi':[(14,60,84),(20,92,120),(34,128,156),(70,164,186),(130,200,214),(190,228,232)],
 'keyk':[(16,16,22),(26,26,34),(40,40,50),(60,60,72),(90,88,100)],
 'keyg':[(70,72,80),(100,102,110),(132,134,140),(164,164,168),(196,194,192)],
 'keyc':[(124,114,96),(160,150,130),(194,186,166),(218,212,194),(236,232,216)],
 'keybr':[(46,30,22),(70,46,32),(98,68,46),(128,94,66),(160,126,94)],
 'keybl':[(16,28,84),(26,48,132),(44,78,180),(80,116,214),(132,162,232)],
 'keyr':[(80,14,16),(130,22,24),(180,40,36),(214,74,58),(238,124,100)],
 'keyo':[(120,52,10),(176,90,16),(220,132,30),(242,170,64),(250,206,130)],
 'keygr':[(14,60,30),(20,96,44),(34,136,60),(70,172,90),(130,206,140)],
 'screen':[(10,14,22),(16,22,34),(24,32,48),(36,48,66),(56,72,92),(90,108,124)],
 'scrblue':[(14,22,80),(22,36,124),(36,58,170),(64,92,206),(116,140,228)],
 'scramb':[(40,26,10),(70,46,14),(110,74,20),(160,112,34),(210,160,60)],
 'scrgrn':[(10,34,20),(14,56,30),(22,86,42),(40,124,60),(80,170,96)],
 'rgbp':[(46,18,80),(80,30,130),(124,52,186),(170,96,226),(214,160,244)],
 'rgbc':[(10,60,90),(14,100,140),(30,150,190),(80,196,224),(150,226,240)],
 'pcarbon':[(30,30,36),(44,44,50),(56,56,62),(68,68,74),(92,92,98),(124,122,126)],
 'hsgun':[(26,28,38),(40,42,54),(58,60,72),(80,82,94),(110,110,120),(148,146,150)],
 'hsiri':[(40,30,90),(60,60,150),(70,120,190),(120,170,220),(190,200,236)],
 'tan':[(120,104,60),(156,138,82),(186,168,104),(208,192,130),(228,214,160),(242,232,196)],
 'ochre2':[(92,52,16),(132,80,22),(168,110,30),(196,138,48),(220,170,84),(238,202,130)],
 'ypcb':[(120,96,14),(164,134,20),(200,170,34),(222,196,62),(238,220,110),(246,236,160)],
 'keytaupe':[(70,60,54),(98,86,78),(126,112,102),(154,140,128),(184,170,156)],
 'lgreen2':[(20,56,30),(30,84,40),(44,110,50),(64,136,62),(96,164,84),(140,190,116)],
 'rain':[(160,30,30),(220,120,20),(230,200,40),(40,150,60),(30,100,190)],
})
def mk(ar, mm=305, cap=86):
    L=min(cap, round(40+0.15*mm)) if mm else cap
    if ar>=1: w=L; h=max(24,round(L/ar))
    else: h=L; w=max(24,round(L*ar))
    x0=64-w//2; y0=64-h//2
    ic=Icon((x0,y0,x0+w-1,y0+h-1)); ic.W=w; ic.H=h; ic.x0=x0; ic.y0=y0; return ic
def M(ic,u,v,w,h,rot):
    """board-fraction rect -> screen px rect. rot=1: logical frame turned 90 deg CW (logical top -> screen right)."""
    if rot==1: u,v,w,h=1-v-h,u,h,w
    elif rot==3: u,v,w,h=v,1-u-w,h,w
    elif rot==2: u,v=1-u-w,1-v-h
    x0=ic.x0+round(u*ic.W); y0=ic.y0+round(v*ic.H); x1=ic.x0+round((u+w)*ic.W)-1; y1=ic.y0+round((v+h)*ic.H)-1
    return x0,y0,max(x0,x1),max(y0,y1)
def ramp(r): return R[r] if isinstance(r,str) else r
def board(ic,pcb,seed,cut=None,shape=None):
    x0,y0,x1,y1=ic.box
    ic.rect(x0,y0,x1,y1,pcb,.45,.5,'pcb',band=.6)
    r=ramp(pcb)
    # in-family trace grain: short horizontal/vertical runs one step darker (same //48 family)
    for i in range(60):
        h=zlib.crc32(f"{seed}:t{i}".encode()); x=x0+3+h%max(1,(x1-x0-6)); y=y0+3+(h>>8)%max(1,(y1-y0-6)); L=3+(h>>16)%7
        for k in range(L):
            xx,yy=(x+k,y) if (h>>24)&1 else (x,y+k)
            if x0+2<=xx<=x1-2 and y0+2<=yy<=y1-2 and ic.px[yy][xx] in r:
                j=r.index(ic.px[yy][xx]); 
                if j>0 and K.fam(r[j-1])==K.fam(r[j]): ic.px[yy][xx]=r[j-1]
    if shape: shape(ic)
def item(ic,it,rot):
    t=it[0]
    if t=='batt':
        _,u,v,s=it; x0,y0,x1,y1=M(ic,u,v,s,s*ic.W/ic.H if rot in(0,2) else s*ic.H/ic.W,rot); r=max(2,(x1-x0)//2)
        ic.dot(x0+r,y0+r,r,'hsalu',.5,.5,'batt'); return
    u,v,w,h=it[1:5]; x0,y0,x1,y1=M(ic,u,v,w,h,rot); a=it[5] if len(it)>5 else None; extra=it[6:] 
    if t=='blk': ic.rect(x0,y0,x1,y1,a,.45,.6,'blk')
    elif t=='chip':
        ic.rect(x0,y0,x1,y1,a or 'chip',.4,.6,'chip')
    elif t=='chips':   # fused DIP banks: cols x rows, in-family seams, silver pin ticks on long edges
        cols,rows=extra[0],extra[1]; rr=ramp(a or 'chip')
        ic.rect(x0,y0,x1,y1,rr,.4,.5,'chip')
        cw=(x1-x0+1)/cols; rh=(y1-y0+1)/rows
        for c in range(1,cols):
            x=x0+round(c*cw)
            for y in range(y0,y1+1):
                if (y-y0)%max(2,round(rh))>0: ic.put(x,y,rr[0],'chip')
        for rw in range(1,rows):
            y=y0+round(rw*rh)
            for x in range(x0,x1+1): ic.put(x,y,K.R['spin'][1] if x%2==0 else rr[0],'chip')
    elif t=='slot':
        rr=ramp(a); ic.rect(x0,y0,x1,y1,rr,.5,.5,'slot',band=.3)
        if x1-x0>=y1-y0:
            ym=(y0+y1)//2
            for x in range(x0+1,x1): ic.put(x,ym,rr[0],'slot')
            for kx in (extra[0] if extra else []): ic.put(x0+round(kx*(x1-x0)),ym,rr[2],'slot')
        else:
            xm=(x0+x1)//2
            for y in range(y0+1,y1): ic.put(xm,y,rr[0],'slot')
    elif t=='zif':
        ic.rect(x0,y0,x1,y1,a or 'zif',.5,.5,'zif')
        rr=ramp(a or 'zif')
        for y in range(y0+2,y1-1):
            for x in range(x0+2,x1-3):
                if (x+y)%2==0 and (x-x0)%2==0: ic.put(x,y,rr[1],'zif')
        for y in range(y0+1,y1): ic.put(x1-1,y,K.R['spin'][2],'zif')   # lever
    elif t=='lga':
        ic.rect(x0,y0,x1,y1,'hsalu',.55,.5,'lga'); ic.rect(x0+2,y0+3,x1-2,y1-3,'chip',.35,.4,'lga')
        ic.rect(x0+4,y0+5,x1-4,y1-5,'cer',.45,.4,'lga',bev=False)
        for y in range(y0+5,y1-4):
            for x in range(x0+4,x1-3):
                if (x+y)%2: ic.put(x,y,R['cer'][1],'lga')
        if extra and extra[0]=='cpu': ic.rect(x0+4,y0+5,x1-4,y1-5,'hsalu',.6,.5,'lga')
    elif t=='am':      # AMD PGA/AM5 socket: cream/white/black body, pin field
        rr=ramp(a or 'zif'); ic.rect(x0,y0,x1,y1,rr,.5,.5,'am')
        for y in range(y0+2,y1-1):
            for x in range(x0+2,x1-4):
                if (x%2==0 and y%2==0): ic.put(x,y,rr[1],'am')
        for y in range(y0+1,y1): ic.put(x1-2,y,rr[3],'am')
    elif t=='hs':
        rr=ramp(a); ic.rect(x0,y0,x1,y1,rr,.5,.6,'hs')
        st=extra[0] if extra else 'fin'
        if st=='fin':
            hor=(x1-x0)>=(y1-y0)
            for y in range(y0+1,y1):
                for x in range(x0+1,x1):
                    if (x%3==0) if hor else (y%3==0): ic.put(x,y,rr[1],'hs')
        elif st=='plate': ic.streak(x0,y0,x1,y1,a,(x1-x0)//3,3,'hs')
        elif st=='pipe':
            yy=(y0+y1)//2
            for x in range(x0,x1+1):
                for d in (0,1): ic.put(x,yy+d,R['hscu'][3-d],'hs')
    elif t=='io':
        ic.rect(x0,y0,x1,y1,a or 'hsalu',.5,.6,'io')
        rr=ramp(a or 'hsalu'); hor=(x1-x0)>(y1-y0); n=4
        for i in range(1,n):
            if hor:
                x=x0+round(i*(x1-x0)/n)
                for y in range(y0+1,y1): ic.put(x,y,rr[0],'io')
            else:
                y=y0+round(i*(y1-y0)/n)
                for x in range(x0+1,x1): ic.put(x,y,rr[0],'io')
    elif t=='caps':
        rr=ramp(a or 'slotk'); 
        for y in range(y0,y1+1,3):
            for x in range(x0,x1+1,3):
                ic.put(x,y,rr[3],'cap'); ic.put(x+1,y,rr[1],'cap'); ic.put(x,y+1,rr[1],'cap'); ic.put(x+1,y+1,rr[0],'cap')
    elif t=='keys':   # keyboard grid: recess plate + key caps
        rr=ramp(a); cols,rows=extra[0],extra[1]; acc=extra[2] if len(extra)>2 else []
        ic.rect(x0,y0,x1,y1,'keyk',.25,.3,'kplate')
        pw=(x1-x0+1)/cols; ph=(y1-y0+1)/rows
        for rw in range(rows):
            for c in range(cols):
                kr=rr
                for (ar_,ac0,ac1,ramp_) in acc:
                    if ar_==rw and ac0<=c<=ac1: kr=ramp(ramp_)
                kx0=x0+round(c*pw); ky0=y0+round(rw*ph); kx1=x0+round((c+1)*pw)-2; ky1=y0+round((rw+1)*ph)-2
                if rw==rows-1 and tuple(extra[3:4])==('space',) and cols//4<=c<cols*3//4:
                    if c==cols//4: ic.rect(x0+round(c*pw),ky0,x0+round(cols*3//4*pw)-2,ky1,kr,.5,.6,'key')
                    continue
                if kx1>=kx0 and ky1>=ky0: ic.rect(kx0,ky0,kx1,ky1,kr,.5,.6,'key')
    elif t=='screen':
        ic.rect(x0,y0,x1,y1,a or 'screen',.4,.5,'scr',rad=extra[0] if extra else 0)
        ic.streak(x0,y0,x1,y1,a or 'screen',(x1-x0)//5,2,'scr')
    elif t=='stripe':   # diagonal rainbow (ZX Spectrum): 4 hard bands
        cols=R['rain']
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                d=((x-x0)-(y-y0)+400)//3%5
                ic.put(x,y,cols[d],'stripe')
    elif t=='armor':   # angular shroud: corner cut on the top-left, specular streak, 1 px accent line on the lower edge
        cut=extra[0] if extra else 0; acc=extra[1] if len(extra)>1 else None
        ic.rect(x0,y0,x1,y1,a,.5,.9,'armor',band=.9,cut=max(0,round(cut*(x1-x0))))
        ic.streak(x0,y0,x1,y1,a,(x1-x0)//4,2,'armor')
        if acc:
            for x in range(x0+2,x1-1): ic.put(x,y1-2,ramp(acc)[3],'acc'); ic.put(x,y1-3,ramp(acc)[2],'acc')
    elif t=='deco':    # printed PCB graphics: diagonal bands one step lighter, in family
        rr=ramp(a); per=extra[0] if extra else 9
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                if (x+y)%per<2 and ic.m[y][x]=='pcb' and ic.px[y][x] in rr:
                    j=rr.index(ic.px[y][x]); ic.px[y][x]=rr[min(len(rr)-1,j+2)]
    elif t=='neon':    # RGB/accent block: bevelled, 4x4 Bayer dithered ramp, specular streak (never a flat neon fill)
        ic.rect(x0,y0,x1,y1,a,.5,1.1,'neon',band=1.0)
        ic.streak(x0,y0,x1,y1,a,max(1,(x1-x0)//3),2,'neon')
    elif t=='stripes': # printed PCB graphics: parallel diagonal lines in their own ramp, only over bare PCB
        rr=ramp(a); per=extra[0] if extra else 6; dirn=extra[1] if len(extra)>1 else 1
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                k=(x+y) if dirn>0 else (x-y+400)
                if k%per==0 and (ic.m[y][x]=='pcb' or (len(extra)>2 and ic.m[y][x]=='armor')): ic.put(x,y,rr[1] if (x+y)%4 else rr[2],'pcb2')
    elif t=='hlines':  # horizontal printed traces / vent slots
        rr=ramp(a); per=extra[0] if extra else 3; onpcb=extra[1] if len(extra)>1 else True
        for y in range(y0,y1+1,per):
            for x in range(x0,x1+1):
                if (not onpcb) or ic.m[y][x]=='pcb': ic.put(x,y,rr[1] if x%5 else rr[0],'vent')
    elif t=='din':     # round rear port (DIN / PS2): silver ring, dark centre
        r=max(2,(x1-x0)//2); ic.dot(x0+r,y0+r,r,'hsalu',.5,.6,'din'); ic.put(x0+r,y0+r,R['slotk'][0],'din')
    elif t=='rainband':  # ZX Spectrum corner stripe: 4 diagonal bands red/yellow/green/cyan rising to the right
        cols=[R['keyr'],R['sloty'],R['keygr'],R['rgbc']]; bw=extra[0] if extra else 3; k0=round((x1-x0+y1-y0)*.45)
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                d=(x-x0)+(y-y0)-k0
                if 0<=d<4*bw:
                    c=cols[d//bw]; ic.put(x,y,c[3] if d%bw==0 else (c[1] if d%bw==bw-1 else c[2]),'stripe')
    elif t=='pgram':   # Atari ST slanted function keys: n parallelograms
        n=extra[0]; rr=ramp(a); w=(x1-x0+1)/n
        for i in range(n):
            for y in range(y0,y1+1):
                sh=(y1-y)//2
                for x in range(x0+round(i*w)+sh,x0+round((i+1)*w)-2+sh):
                    if x<=x1+3: ic.put(x,y,rr[3] if y==y0 else (rr[1] if y==y1 else rr[2]),'key')
    elif t=='streak': ic.streak(x0,y0,x1,y1,a,extra[0] if extra else 6,extra[1] if len(extra)>1 else 3)
def build(spec,key,path):
    ar,mm,pcb,items=spec['ar'],spec.get('mm',305),spec['pcb'],spec['items']; rot=spec.get('rot',0)
    ic=mk(ar,mm,spec.get('cap',86))
    kg=spec.get('kg',1.0); base=Icon.key
    ic.key=lambda x,y,_b=base,_i=ic: _b(_i,x,y)*kg
    if spec.get('notch'):   # cut-outs in board-fraction coords (L shapes etc.)
        pass
    board(ic,pcb,key)
    for (u,v,w,h) in spec.get('notch',[]):
        x0,y0,x1,y1=M(ic,u,v,w,h,rot)
        for y in range(y0,y1+1):
            for x in range(x0,x1+1): ic.px[y][x]=K.BG; ic.m[y][x]=None
    for it in items: item(ic,it,rot)
    ic.grain('pcb',pcb if isinstance(pcb,str) else pcb,key,11)
    ic.finish(zlib.crc32(key.encode()))
    return ic.save(path)
