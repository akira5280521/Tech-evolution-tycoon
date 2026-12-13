"""Batch 11B shared server helpers (from 11A specs header)."""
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
