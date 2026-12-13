"""Batch 11A: Server/Research Machines Part 1 (36 icons, 1931 - Jun 1994) v5 SotN specs (SCRATCH, Grok Game Dev,
Dec 12 2026). Straight-on only: cabinets/consoles/towers = front elevation; core plane + TCM = top-down. No text/logos."""
import zlib
from monkit import *
import coolkit as CK
def mk(c,s=7):
    out=[]
    for i in range(4):
        out.append(tuple(max(48*(v//48),min(48*(v//48)+47,v+int((i-1.5)*s))) for v in c))
    return out
NEWR={'crk':(34,32,42),'brs':(176,130,52),'mgrey':(120,124,128),'dgrey':(70,74,84),'lgrey':(188,188,182),
 'ibmred':(170,40,36),'decblu':(36,88,150),'slate':(60,72,96),'pdpbr':(110,66,34),'pdpbl':(110,160,180),
 'magp':(180,50,110),'vblu':(40,90,170),'vwht':(206,206,200),'craysv':(170,176,184),'bench':(186,160,118),
 'cred':(196,40,40),'cdark':(36,34,40),'glasb':(70,130,170),'navyc':(30,40,80),'viol':(96,70,150),
 'redled':(220,40,36),'tred':(214,86,50),'ochre':(170,140,80),'olivt':(150,140,70),'cuw':(190,110,60),
 'ftan':(196,184,150),'gpanel':(150,156,150),'teal2':(60,110,110)}
for k,c in NEWR.items():
    R[k]=mk(c); HI[k]=CK._hi(R[k])
for k in NEWR: assert len({fam(c) for c in R[k]})==1,k
def L(ic,x,y,rp,on=True):
    P(ic,x,y,R[rp][3] if on else R[rp][0],'lamp')
def lamps(ic,x0,y0,cols,rows,px,py,rp,seed,dens=2,off='pdk'):
    for j in range(rows):
        for i in range(cols):
            on=zlib.crc32(f"{seed}:{i}:{j}".encode())%dens==0
            P(ic,x0+i*px,y0+j*py,R[rp][3] if on else R[off][2],'lamp')
def panel(ic,x0,y0,x1,y1,rp,tag=None,gain=.5,base=.5,rad=0):
    blk(ic,x0,y0,x1,y1,rp,tag or "p%d_%d"%(x0,y0),gain=gain,base=base,rad=rad)
def seam(ic,x,y0,y1,rp='pdk',lvl=1):
    vline(ic,x,y0,y1,R[rp][lvl],'seam')
def hseam(ic,x0,x1,y,rp='pdk',lvl=1):
    hline(ic,x0,x1,y,R[rp][lvl],'seam')
def toggles(ic,x0,y,n,pitch,rp,h=3):
    for i in range(n):
        x=x0+i*pitch
        for yy in range(y,y+h): P(ic,x,yy,R[rp][3] if yy==y else R[rp][1],'tog')
S={}
def reg(f): S[f.__name__.replace('_','-')]=f; return f
@reg
def tab601():
    ic=CI(20,24,106,104)
    panel(ic,22,50,104,57,'crk','top',gain=.8)
    panel(ic,34,30,72,49,'dgrey','mech',gain=.8)
    for x in range(37,70,4): panel(ic,x,26,x+2,31,'mgrey','tooth%d'%x,gain=.6)
    panel(ic,76,24,96,49,'mgrey','hopper',gain=.8)
    for x in range(79,95,3): vline(ic,x,26,47,R['dgrey'][0],'fing')
    panel(ic,26,40,33,49,'crk','plug',gain=.6)
    panel(ic,58,52,70,55,'brs','plate',gain=.6)
    # legs (cabriole) and relay rack between
    for lx,d in ((24,1),(98,-1)):
        pts=[(lx,58),(lx+6,58),(lx+6+3*d if d>0 else lx+3,80),(lx+5,102),(lx+1,102),(lx+(0 if d>0 else 3),80)]
        poly(ic,[(lx,58),(lx+6,58),(lx+5,80),(lx+6,102),(lx+1,102),(lx+2,80)] if d>0 else [(lx,58),(lx+6,58),(lx+4,80),(lx+5,102),(lx,102),(lx+1,80)],'crk','leg%d'%lx)
    panel(ic,34,60,92,92,'dgrey','rack',gain=.6)
    for j in range(4):
        for i in range(6): panel(ic,37+i*9,63+j*7,43+i*9,67+j*7,'gry','rel%d%d'%(i,j),gain=.7)
    panel(ic,36,62,52,90,'lgrey','box',gain=.9)
    panel(ic,80,62,90,90,'crk','boxr',gain=.4,base=.3)
    return ic
@reg
def mark1():
    ic=CI(20,26,108,104)
    panel(ic,22,64,106,69,'lgrey','desk',gain=.8)
    panel(ic,24,70,46,102,'mgrey','pedL',gain=.7); panel(ic,82,70,104,102,'mgrey','pedR',gain=.7)
    for y in (78,90): body(ic,28,y,42,y+2,'dgrey','pull%d'%y,gain=.4)
    for y in (78,90): body(ic,86,y,100,y+2,'dgrey','pullr%d'%y,gain=.4)
    panel(ic,40,28,100,63,'gpanel','cons',gain=.8)
    for i,cx in enumerate((52,64,76)): disc(ic,cx,38,5,'blk','crt%d'%i,gain=.4); tiny(ic,(cx-1)-1,(37)-1,(cx-1)+1,(37)+1,'mphg','crtg%d'%i)
    disc(ic,90,38,4,'blk','crt3',gain=.4)
    lamps(ic,44,50,27,3,2,3,'amb','m1',2)
    toggles(ic,46,58,12,4,'nk',3)
    panel(ic,24,48,38,63,'dgrey','tty',gain=.7)
    return ic
@reg
def ibm701():
    ic=CI(22,20,104,106)
    panel(ic,24,22,102,104,'mgrey','frame',gain=1.2,base=.4)
    for (y0,y1) in ((26,58),(62,86)):
        panel(ic,30,y0,96,y1,'blk','mesh%d'%y0,gain=.5)
        perf_over(ic,31,y0+1,95,y1-1,'gry','sq',2,1)
    for y in range(90,103,3): panel(ic,28,y,98,y+1,'dgrey','louv%d'%y,gain=.6,base=.2)
    panel(ic,98,26,101,100,'dgrey','side',gain=.4)
    return ic
@reg
def sm_core():
    ic=CI(20,20,106,106)
    panel(ic,22,22,104,104,'olivt','pcb',gain=.7)
    panel(ic,36,36,90,90,'cuw','wires',gain=.5)
    for y in range(37,90):
        for x in range(37,90):
            if (x%3==0) or (y%3==0): P(ic,x,y,R['blk'][1] if (x+y)%2 else R['crk'][2],'core')
    for x in range(26,101,3):
        P(ic,x,25,R['nk'][3],'pin'); P(ic,x,26,R['nk'][1],'pin'); P(ic,x,100,R['nk'][3],'pin'); P(ic,x,101,R['nk'][1],'pin')
    for y in range(30,97,3):
        P(ic,25,y,R['nk'][3],'pin'); P(ic,26,y,R['nk'][1],'pin'); P(ic,100,y,R['nk'][3],'pin'); P(ic,101,y,R['nk'][1],'pin')
    for x in range(30,98,6): vline(ic,x,28,34,R['cuw'][3],'tr'); vline(ic,x,92,98,R['cuw'][3],'tr')
    return ic
@reg
def ibm704():
    ic=CI(26,18,100,106)
    panel(ic,28,20,98,104,'lgrey','cab',gain=1.1,base=.35)
    panel(ic,34,26,92,64,'dgrey','lp',gain=.6)
    panel(ic,30,84,96,102,'dgrey','lowr',gain=.6,base=.3)
    lamps(ic,37,29,19,12,3,3,'wht','704',2)
    panel(ic,34,68,92,74,'gpanel','sw',gain=.5)
    toggles(ic,36,69,19,3,'rdl',3)
    panel(ic,30,78,96,82,'mgrey','shelf',gain=.7)
    seam(ic,63,84,102,'mgrey',0)
    return ic
@reg
def ibm650():
    ic=CI(24,18,104,106)
    panel(ic,26,20,102,104,'dgrey','cab',gain=.8)
    panel(ic,32,26,96,52,'blk','disp',gain=.5)
    for i in range(10):
        for j in range(7): L(ic,35+i*6,29+j*3,'amb',(i*3+j)%3!=0); L(ic,36+i*6,29+j*3,'amb',(i+j)%4==0)
    panel(ic,32,56,96,66,'gpanel','dial',gain=.5)
    for i in range(10): tiny(ic,(36+i*6)-1,(61)-1,(36+i*6)+1,(61)+1,'blk','d%d'%i)
    seam(ic,64,70,102,'pdk',1)
    for x in (58,70): panel(ic,x,82,x+1,88,'alu','h%d'%x,gain=.4)
    return ic
@reg
def ibm1401():
    ic=CI(18,22,110,104)
    panel(ic,20,24,108,102,'cdark','cab',gain=.8)
    panel(ic,20,24,34,102,'vblu','end',gain=.8)
    panel(ic,40,30,102,52,'mgrey','cons',gain=.6)
    lamps(ic,43,33,29,5,2,4,'wht','1401',2)
    for x in (70,):
        seam(ic,x,56,100,'pdk',0)
    for x in range(42,100,4): vline(ic,x,58,62,R['dgrey'][3],'vent')
    for x in (66,74): panel(ic,x,74,x+1,82,'alu','hd%d'%x,gain=.4)
    return ic
@reg
def ibm7090():
    ic=CI(18,34,110,100)
    panel(ic,26,36,102,58,'vwht','back',gain=.7)
    panel(ic,30,39,98,55,'ibmb','lp',gain=.5)
    lamps(ic,32,41,33,5,2,3,'wht','7090',2)
    panel(ic,20,60,108,66,'wht','desk',gain=.9)
    panel(ic,24,67,104,98,'mgrey','base',gain=.8,base=.35)
    for i,c in enumerate(('rdl','laby','labb','rdl','grnl','laby')):
        panel(ic,30+i*7,70,34+i*7,73,c,'b%d'%i,gain=.4)
    seam(ic,64,76,96,'dgrey',0)
    return ic
@reg
def pdp1():
    ic=CI(18,28,110,100)
    panel(ic,20,30,108,98,'gun','bez',gain=.8)
    panel(ic,24,34,104,94,'blk','face',gain=.4)
    for x0,w in ((28,8),(40,8),(52,38),(94,8)):
        panel(ic,x0,38,x0+w,80,'crk','grp%d'%x0,gain=.4)
    for j in range(7):
        for i in range(18): L(ic,55+i*2,41+j*5,'wht',(i*7+j*3)%5<2)
    for j in range(6): L(ic,32,42+j*6,'wht',j%2==0); L(ic,44,42+j*6,'wht',j%3==0); L(ic,98,42+j*6,'wht',j%2==1)
    for i in range(7): tiny(ic,(32+i*9)-1,(88)-1,(32+i*9)+1,(88)+1,'nk','k%d'%i)
    panel(ic,92,85,102,91,'ftan','plate',gain=.4)
    return ic
@reg
def cdc6600():
    ic=CI(18,26,110,104)
    panel(ic,30,28,98,64,'ftan','hood',gain=.8)
    panel(ic,34,34,94,60,'navyc','face',gain=.5)
    for cx in (52,76):
        disc(ic,cx,47,10,'mglc','scr%d'%cx,gain=.6); ring(ic,cx,47,11,R['pdk'][1],'sr%d'%cx)
    panel(ic,20,66,108,72,'ftan','desk',gain=.8)
    panel(ic,46,67,82,71,'lgrey','kb',gain=.5)
    panel(ic,34,74,94,94,'blk','base',gain=.5)
    hslots(ic,36,76,92,92,'gun',2,2)
    for lx in (24,102): panel(ic,lx,73,lx+3,102,'gun','leg%d'%lx,gain=.5)
    return ic
@reg
def pdp8():
    ic=CI(38,18,92,108)
    panel(ic,40,20,90,106,'pdpbl','cab',gain=.8)
    panel(ic,44,24,86,54,'pdpbr','smoke',gain=.6)
    seam(ic,65,24,54,'pdk',1)
    panel(ic,44,58,86,70,'blk','fp',gain=.4)
    lamps(ic,46,60,20,2,2,3,'amb','p8',2)
    for i in range(12): P(ic,47+i*3,66,R['org' if (i//3)%2==0 else 'wht'][3],'sw'); P(ic,47+i*3,67,R['org' if (i//3)%2==0 else 'wht'][1],'sw')
    panel(ic,44,74,86,102,'teal2','low',gain=.6,base=.4)
    seam(ic,65,74,102,'pdk',0)
    return ic
@reg
def sm_2361():
    ic=CI(20,30,108,98)
    poly(ic,[(22,40),(106,40),(106,82),(96,96),(32,96),(22,86)],'alu','frame')
    panel(ic,28,44,100,84,'pcbG','pcb',gain=.6)
    for x0 in (36,72): panel(ic,x0,32,x0+18,39,'gf','tab%d'%x0,gain=.5); [vline(ic,x,33,38,R['gf'][0],'tf') for x in range(x0+2,x0+17,2)]
    for i in range(6): panel(ic,32+i*8,50,37+i*8,62,'blk','chip%d'%i,gain=.4)
    for cx,cy in ((40,74),(48,76),(56,72)): disc(ic,cx,cy,3,'lav','cap%d'%cx,gain=.5)
    panel(ic,80,48,96,58,'wlab','lab',gain=.3)
    panel(ic,70,66,96,80,'dkgreen' if 'dkgreen' in R and len(R['dkgreen'])==4 else 'pg','grid',gain=.4)
    return ic
@reg
def s360():
    ic=CI(20,22,108,104)
    panel(ic,22,24,106,102,'ibmred','cab',gain=.8)
    panel(ic,32,28,96,70,'lgrey','cons',gain=.7)
    panel(ic,36,31,92,52,'dgrey','roll',gain=.4)
    lamps(ic,38,33,27,6,2,3,'wht','360',2)
    for i in range(8): tiny(ic,(40+i*7)-1,(59)-1,(40+i*7)+1,(59)+1,'blk','rs%d'%i)
    toggles(ic,38,64,18,3,'nk',3)
    panel(ic,26,72,102,77,'lgrey','shelf',gain=.8)
    seam(ic,64,80,100,'rdk',0)
    return ic
@reg
def pdp10():
    ic=CI(18,22,110,104)
    panel(ic,20,24,46,102,'decblu','blue',gain=.8)
    panel(ic,48,24,108,102,'blk','blk',gain=.6)
    panel(ic,52,28,104,34,'gun','lp',gain=.4); lamps(ic,54,30,25,2,2,2,'amb','p10',2)
    for cx in (60,78,96):
        disc(ic,cx,48,7,'wht','reel%d'%cx,gain=.6); tiny(ic,(cx)-1,(48)-1,(cx)+1,(48)+1,'gun','hub%d'%cx)
    panel(ic,52,60,104,70,'gun','sw',gain=.4); toggles(ic,54,62,25,2,'amb',3)
    hslots(ic,52,76,104,98,'gun',3,1)
    return ic
@reg
def cdc7600():
    ic=CI(18,26,110,102)
    panel(ic,20,28,108,34,'ftan','top',gain=.7)
    for i,x in enumerate((20,38,56,74,92)):
        rp='slate'
        panel(ic,x,35,x+15,100,rp,'d%d'%i,gain=.7,base=.45 if i in (1,2,3) else .55)
        seam(ic,x+16,35,100,'pdk',0) if x<92 else None
    for x in (25,43,61,79,97): panel(ic,x,60,x+5,62,'alu','hd%d'%x,gain=.4)
    panel(ic,40,86,88,100,'pdpbr','desk',gain=.6)
    return ic
@reg
def pdp1120():
    ic=CI(18,32,110,96)
    panel(ic,20,34,108,94,'ftan','bez',gain=.8)
    panel(ic,26,40,102,88,'blk','face',gain=.4)
    panel(ic,28,43,100,49,'magp','stripe',gain=.5)
    lamps(ic,30,56,36,2,2,5,'rdl','1120',2)
    for i in range(18):
        rp='magp' if (i//3)%2==0 else 'rdl'
        panel(ic,30+i*4,72,32+i*4,82,rp,'pad%d'%i,gain=.6)
    return ic
@reg
def sm_mos145():
    ic=CI(18,24,110,104)
    panel(ic,20,26,40,100,'pdpbl','side',gain=.8)
    panel(ic,42,26,94,100,'cdark','cab',gain=.7)
    panel(ic,46,32,90,64,'blk','cons',gain=.4)
    lamps(ic,48,35,21,5,2,3,'rdl','145',2)
    lamps(ic,48,52,21,3,2,3,'wht','145b',2)
    panel(ic,42,66,108,72,'wht','shelf',gain=.8)
    panel(ic,96,26,108,65,'pdpbl','side2',gain=.6)
    hslots(ic,46,78,90,96,'gun',3,2)
    return ic
@reg
def cray1():
    ic=CI(20,20,106,106)
    panel(ic,22,78,104,100,'bench','bench',gain=.8)
    for x in range(36,92,13): seam(ic,x,80,98,'nbr',0)
    panel(ic,40,22,86,77,'craysv','tower',gain=.8)
    for x in range(44,84,6): panel(ic,x,24,x+1,76,'slate','st%d'%x,gain=.3)
    hseam(ic,24,102,89,'nbr',1)
    return ic
@reg
def sa_ap120b():
    ic=CI(30,18,98,108)
    panel(ic,32,20,96,106,'mgrey','cab',gain=.8)
    panel(ic,36,24,92,36,'red','lugs',gain=.5)
    for x in range(38,90,6): panel(ic,x,26,x+2,34,'cu','lug%d'%x,gain=.5)
    panel(ic,36,38,92,80,'blk','cage',gain=.4)
    for x in range(38,91,3): vline(ic,x,40,78,R['pcbG'][2 if x%2 else 1],'card')
    for x in range(40,90,8): vline(ic,x,40,78,R['gf'][1],'cbl')
    panel(ic,36,84,92,102,'dgrey','lower',gain=.5)
    hslots(ic,38,86,90,100,'gun',3,1)
    return ic
@reg
def tandem():
    ic=CI(20,22,108,106)
    for k,x in enumerate((22,66)):
        panel(ic,x,24,x+38,96,'ochre','c%d'%k,gain=.8)
        for xx in range(x+6,x+34,6): vline(ic,xx,30,90,R['ochre'][0],'rib')
        panel(ic,x+4,28,x+34,34,'navyc','band%d'%k,gain=.5)
        for i in range(4): L(ic,x+8+i*3,31,'grnl')
        panel(ic,x,97,x+38,104,'cdark','plinth%d'%k,gain=.4)
    return ic
@reg
def vax780():
    ic=CI(26,18,102,108)
    panel(ic,28,20,100,106,'vwht','cab',gain=1.2,base=.4)
    panel(ic,28,20,100,30,'decblu','band',gain=.6)
    panel(ic,32,23,44,27,'blk','plate',gain=.3)
    seam(ic,64,32,104,'gry',0)
    for x0 in (32,68):
        hslots(ic,x0,36,x0+28,46,'gry',2,0); hslots(ic,x0,84,x0+28,94,'gry',2,0)
    for x in (61,67): panel(ic,x,62,x+1,70,'gun','h%d'%x,gain=.3)
    return ic
@reg
def ibm3081():
    ic=CI(22,22,106,106)
    poly(ic,[(30,24),(98,24),(104,30),(104,98),(98,104),(30,104),(24,98),(24,30)],'alu','frame')
    for cx,cy in ((29,29),(99,29),(29,99),(99,99)): disc(ic,cx,cy,3,'gun','ear%d%d'%(cx,cy),gain=.5)
    panel(ic,38,38,90,90,'gf','pist',gain=.6)
    for y in range(40,89,3):
        for x in range(40,89,3): P(ic,x,y,R['gf'][0],'grid')
    panel(ic,34,34,94,36,'dgrey','lip',gain=.4)
    led(ic,96,62,'blu',2,3)
    return ic
@reg
def sa_fps164():
    ic=CI(34,18,94,108)
    panel(ic,36,20,92,106,'teal2','cab',gain=.8)
    panel(ic,36,20,92,34,'lgrey','head',gain=.7)
    panel(ic,40,24,62,30,'dgrey','plate',gain=.3)
    seam(ic,64,36,100,'pdk',1)
    lamps(ic,70,26,8,2,2,3,'grnl','164',2)
    for x in (60,68): panel(ic,x,62,x+1,70,'alu','h%d'%x,gain=.3)
    panel(ic,36,101,92,106,'cdark','plinth',gain=.4)
    return ic
@reg
def xmp():
    ic=CI(20,20,106,106)
    panel(ic,22,80,104,100,'cred','bench',gain=.8)
    for x in range(34,96,12): seam(ic,x,82,98,'rdk',0)
    panel(ic,44,22,82,79,'cred','tower',gain=.8,base=.42)
    for x in range(48,80,6): panel(ic,x,24,x+1,78,'cdark','st%d'%x,gain=.3)
    hseam(ic,24,102,90,'rdk',1)
    return ic
@reg
def ibm3090():
    ic=CI(18,30,110,100)
    panel(ic,20,32,108,98,'vwht','cab',gain=.8)
    panel(ic,20,32,34,98,'viol','endL',gain=.7); panel(ic,94,32,108,98,'viol','endR',gain=.6)
    for x in (50,64,78): seam(ic,x,36,96,'gry',0)
    panel(ic,38,40,90,46,'gry','band',gain=.4)
    for i in range(4): L(ic,40+i*3,43,'grnl')
    hslots(ic,38,80,90,92,'gry',3,0)
    return ic
@reg
def microvax():
    ic=CI(30,18,98,108)
    panel(ic,32,20,96,106,'beige','cab',gain=.8)
    panel(ic,32,20,36,106,'decblu','stL',gain=.6); panel(ic,92,20,96,106,'decblu','stR',gain=.5)
    panel(ic,40,26,88,46,'lgrey','drv',gain=.6)
    panel(ic,44,30,62,42,'dgrey','fd',gain=.4); panel(ic,66,30,84,42,'dgrey','fd2',gain=.4)
    hline(ic,46,60,36,R['blk'][0],'sl'); hline(ic,68,82,36,R['blk'][0],'sl')
    panel(ic,40,52,88,64,'lgrey','ctl',gain=.6)
    panel(ic,62,55,84,61,'blk','btns',gain=.3)
    for i in range(3): panel(ic,65+i*6,56,68+i*6,60,'wht','b%d'%i,gain=.3)
    hslots(ic,40,72,88,100,'gry',2,0)
    return ic
@reg
def cray2():
    ic=CI(18,26,110,104)
    panel(ic,20,48,82,100,'dgrey','body',gain=1.0,base=.5)
    for x in range(24,80,7): vline(ic,x,50,82,R['blk'][1],'rib')
    for i,x in enumerate(range(22,80,10)): panel(ic,x,84,x+8,98,'cred','red%d'%i,gain=.6)
    panel(ic,84,28,106,100,'slate','tank',gain=.6,base=.35)
    for y in range(34,96,7):
        for x in (88,95,101): P(ic,x+(y%3),y,R['glasb'][3],'bub')
    panel(ic,84,90,106,100,'cdark','tbase',gain=.4)
    return ic
@reg
def cm2():
    ic=CI(24,24,104,104)
    panel(ic,26,26,102,102,'cdark','cube',gain=.8)
    seam(ic,64,26,102,'pdk',0); hseam(ic,26,102,64,'pdk',0)
    for qx in (32,70):
        for qy in (32,70):
            panel(ic,qx,qy,qx+24,qy+26,'rdk','q%d%d'%(qx,qy),gain=.3)
            for y in range(qy+2,qy+25,2):
                for x in range(qx+2,qx+23,2):
                    if zlib.crc32(f"cm2:{x}:{y}".encode())%3: P(ic,x,y,R['redled'][3 if (x+y)%4 else 1],'led')
    return ic
@reg
def ymp():
    ic=CI(20,20,106,106)
    panel(ic,22,82,104,100,'gun','bench',gain=.8)
    for x in range(34,96,12): seam(ic,x,84,98,'pdk',1)
    panel(ic,42,22,84,81,'navyc','tower',gain=.8)
    panel(ic,60,24,66,79,'wht','strip',gain=.5)
    for x in (48,54,72,78): vline(ic,x,24,80,R['pdk'][1],'seam')
    return ic
@reg
def as400():
    ic=CI(18,30,110,100)
    panel(ic,20,32,108,98,'lgrey','cab',gain=.8)
    for i,x in enumerate((24,44,64)):
        panel(ic,x,36,x+17,94,'gry','col%d'%i,gain=.5)
        for y in range(40,92,5): hline(ic,x+2,x+15,y,R['dgrey'][1],'bay'); P(ic,x+3,y+2,R['rdl'][3],'mk')
    panel(ic,86,36,104,94,'gry','ctl',gain=.5)
    panel(ic,89,42,101,52,'mglk','win',gain=.4)
    for y in range(60,90,4): hline(ic,89,101,y,R['dgrey'][1],'v')
    return ic
@reg
def towerT4():
    ic=CI(36,20,92,106)
    panel(ic,38,22,90,100,'putty','cab',gain=.8)
    panel(ic,44,28,84,36,'mb17','bay1',gain=.5); panel(ic,44,38,84,46,'mb17','bay2',gain=.5)
    hline(ic,46,82,32,R['mb17'][0],'s'); hline(ic,46,82,42,R['mb17'][0],'s')
    panel(ic,44,50,84,54,'blk','strip',gain=.3)
    panel(ic,50,58,78,62,'putty','fdd',gain=.5); hline(ic,52,72,60,R['blk'][1],'fs')
    tiny(ic,(56)-1,(70)-1,(56)+1,(70)+1,'gry','pwr'); led(ic,62,69,'grnl',2,2)
    panel(ic,44,76,84,97,'mb17d','vent',gain=.5)
    for y in range(78,96,3):
        for x in range(46,84,3): P(ic,x,y,R['pdk'][1],'vh')
    panel(ic,40,101,88,104,'gry','foot',gain=.4)
    return ic
@reg
def systempro():
    ic=CI(34,18,94,108)
    panel(ic,36,20,92,106,'wht','cab',gain=.8)
    for j in range(4):
        panel(ic,42,26+j*9,86,33+j*9,'ltg','bay%d'%j,gain=.5); hline(ic,44,84,30+j*9,R['dgrey'][0],'s')
    tiny(ic,(82)-1,(66)-1,(82)+1,(66)+1,'gun','key')
    led(ic,44,65,'amb',2,2); led(ic,48,65,'grnl',2,2)
    for y in range(72,102,3): hline(ic,42,86,y,R['gry'][0],'louv')
    return ic
@reg
def c90():
    ic=CI(28,18,100,108)
    panel(ic,30,20,98,98,'navyc','cab',gain=.8)
    panel(ic,42,22,86,96,'cred','red',gain=.8)
    for y in (46,70): hseam(ic,42,86,y,'rdk',0)
    panel(ic,74,26,84,34,'gry','scr',gain=.4)
    panel(ic,28,99,100,106,'gun','plinth',gain=.5)
    return ic
@reg
def cm5():
    ic=CI(18,20,110,106)
    for x in (20,80):
        panel(ic,x,22,x+28,104,'cdark','t%d'%x,gain=.8)
        for xx in range(x+2,x+27,2): vline(ic,xx,24,102,R['blk'][1],'rib')
        for y in range(30,96,3): P(ic,x+12+(y//3)%3,y,R['redled'][3],'led'); P(ic,x+18-(y//3)%2,y,R['redled'][2],'led')
    panel(ic,50,52,78,104,'gun','link',gain=.6)
    for xx in range(52,77,2): vline(ic,xx,54,102,R['blk'][2],'rib2')
    return ic
@reg
def t3d():
    ic=CI(22,20,106,106)
    panel(ic,24,22,104,98,'gry','cab',gain=.8)
    for j in range(6):
        for i in range(2): panel(ic,30+i*30,26+j*12,56+i*30,36+j*12,'tred','d%d%d'%(i,j),gain=.6,rad=1)
    panel(ic,90,30,102,50,'dgrey','side',gain=.5)
    panel(ic,24,99,104,104,'cdark','base',gain=.4)
    return ic
@reg
def beowulf():
    ic=CI(18,20,110,106)
    for x in (20,104): panel(ic,x,22,x+4,104,'ochre','up%d'%x,gain=.7)
    for y in (24,62,100): panel(ic,20,y,108,y+3,'ochre','sh%d'%y,gain=.7)
    for row,y0 in ((0,34),(1,72)):
        for i in range(7):
            x=27+i*11; panel(ic,x,y0,x+8,y0+27,'beige','pc%d%d'%(row,i),gain=.6)
            hline(ic,x+1,x+7,y0+5,R['dgrey'][1],'b'); P(ic,x+2,y0+22,R['grnl'][3],'l')
    panel(ic,60,28,76,33,'gun','sw',gain=.4)
    for x in range(30,100,4): P(ic,x,66+(x//4)%3,R['laby'][2],'cab')
    return ic
ORDER=['tab601','mark1','ibm701','sm-core','ibm704','ibm650','ibm1401','ibm7090','pdp1','cdc6600','pdp8','sm-2361','s360',
 'pdp10','cdc7600','pdp1120','sm-mos145','cray1','sa-ap120b','tandem','vax780','ibm3081','sa-fps164','xmp','ibm3090',
 'microvax','cray2','cm2','ymp','as400','towerT4','systempro','c90','cm5','t3d','beowulf']
assert set(ORDER)==set(S) and len(ORDER)==36
