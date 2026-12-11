"""Draws the measured bare-board specs (bare_specs.B) onto a gpukit card."""
from gpukit import R
from bare_specs import B
def draw(c,k):
    if k in ("v-herc","v-voodoo3"): c.noband=True
    sp=B[k]; bx0,by0,bx1,by1=sp['board']; mir=sp.get('mirror')
    def U(x):
        u=(x-bx0)/(bx1-bx0); return 1-u if mir else u
    def V(y): return (y-by0)/(by1-by0)
    def box(x0,y0,x1,y1):
        a,b=sorted((U(x0),U(x1))); return max(0,a),max(0,V(y0)),min(1,b),min(1,V(y1))
    c.fill(0,0,1,1,sp['pcb'],.44,.5,'pcb',cut=1,band=.35); c.traces(0,0,1,1,sp['pcb'],__import__("zlib").crc32(k.encode())%97)
    if any(i[0]=='chamfer' for i in sp['items']):
        for y in range(c.y0,c.y0+5):
            for x in range(c.x1-(4-(y-c.y0)),c.x1+1): c.px[y][x]=c.px[0][0]; c.m[y][x]=None
    fing=[]
    for it in sp['items']:
        t=it[0]
        if t=='chamfer': continue
        if t=='fing': fing.append(it[1:]); continue
        u0,v0,u1,v1=box(*it[1:5]); a=it[5:]
        if t in('dipgrid','dipcol'): c.dips(u0,v0,u1,v1,a[0],a[1])
        elif t=='rows': c.dips(u0,v0,u1,v1,a[1],a[0],a[2] if len(a)>2 else 'chip')
        elif t=='chip': c.chip(u0,v0,u1,v1,a[0] if a else 'chip',legs=not a or a[0]=='chip')
        elif t=='dip': c.chip(u0,v0,u1,v1,a[0] if a else 'chip',False)
        elif t=='hs': c.fins(u0,v0,u1,v1,'black' if k=='v-vdm1' else ('gun' if k=='v-voodoo3' else 'alu'),pitch=2)
        elif t=='fanhs': c.fill(u0,v0,u1,v1,'black',.35,.25,'hs'); c.fan((u0+u1)/2,(v0+v1)/2,min(c.X(u1)-c.X(u0),c.Y(v1)-c.Y(v0))/2-1,7,'black','black','gun',a[0])
        elif t=='ribbon':
            cols=['red','orange','yellow','lime','blue','purple','white']; y0,y1=c.Y(v0),c.Y(v1)
            for y in range(y0,y1+1):
                for x in range(c.X(u0),c.X(u1)+1): c.put(x,y,R[cols[(y-y0)%len(cols)]][2],'ribbon')
        elif t=='caps':
            n=a[1]
            for i in range(n):
                x=c.X(u0+(u1-u0)*((i*37)%n)/n); y=c.Y(v0+(v1-v0)*((i*53)%n)/n)
                if c.m[y][x] in('pcb','trace'): c.rect(x,y,x+1,y+1,a[0],.6,.2,'cap',edge=False)
        elif t in('cap','label','plate','dot','panel','conn','hdr'):
            col=a[0] if a else ('black' if t=='hdr' else 'silver')
            if t=='plate': col='silver'
            c.fill(u0,v0,u1,v1,col,.5,.3 if t!='plate' else .5,t,band=.3)
            if t=='hdr':
                if c.X(u1)-c.X(u0) < c.Y(v1)-c.Y(v0):   # vertical header: pins run down the centre column (no stray single pixel)
                    for y in range(c.Y(v0)+1,c.Y(v1),2): c.put((c.X(u0)+c.X(u1))//2,y,R['gold'][2],'pin')
                else:
                    for x in range(c.X(u0)+1,c.X(u1),2): c.put(x,(c.Y(v0)+c.Y(v1))//2,R['gold'][2],'pin')
        elif t=='xtal': c.fill(u0,v0,u1,v1,'silver',.62,.3,'xtal',band=.3)
        elif t=='stripes':
            for x in range(c.X(u0),c.X(u1)+1,2):
                for y in range(c.Y(v0),c.Y(v1)+1): c.put(x,y,R[a[0]][3],'res')
        elif t=='reg': c.fill(u0,v0,u1,v1,'black',.4,.3,'reg'); c.fill(u0,v0,u1,v0+(v1-v0)*.3,'silver',.6,.3,'tab')
    return fing
