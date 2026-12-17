"""p2-refined-badges-v5 pass 2: the remaining 23 badge emblems (Grok Game Dev, Dec 14 2026). Approved by Andrew Dec 14 2026; shipped under public/icons/ (see art/staging/p2-refined-badges-v5/README.md).
Same octagon plaque family as pass 1 (build.py). Hand-placed procedural pixels, zlib.crc32 seeds only."""
import sys, os, math, zlib
sys.path.insert(0, os.path.dirname(__file__))
from cpukit import Icon, R
from build import fill, inpoly, plaque
from build import out_dir, save_guarded
R['cell']=[(16,24,64),(26,40,96),(40,62,130),(62,92,166),(98,130,196)]
R['hull']=[(92,96,112),(124,128,140),(156,158,166),(186,186,190),(212,210,206),(234,230,222)]
R['crayred']=[(70,14,20),(110,22,28),(156,34,36),(196,58,50),(226,98,80)]
R['rack']=[(18,20,28),(28,30,40),(40,44,56),(56,60,74),(82,86,100)]
R['cyan']=[(20,70,90),(30,110,130),(50,150,170),(90,190,206),(150,220,230)]
R['glassc']=[(60,90,110),(90,130,150),(130,170,186),(176,206,216),(214,232,236)]
R['wood']=[(60,34,20),(92,54,30),(126,78,44),(160,106,62),(192,140,90)]
R['amber']=[(120,60,10),(180,100,20),(226,150,40),(246,198,90)]
R['ok']=[(20,70,40),(30,110,60),(50,160,80),(110,210,120)]
R['bad']=[(90,20,20),(140,30,30),(196,50,44),(232,96,80)]
R['ylw']=[(110,84,10),(168,128,20),(214,172,40),(240,208,90)]
R['ctnr']=[(70,30,18),(110,48,24),(156,72,34),(196,104,50),(224,140,76)]
def box(ic,x0,y0,x1,y1,ramp,base=.5,gain=.6,m='b',bev=True,rad=0): ic.rect(x0,y0,x1,y1,ramp,base,gain,m,rad=rad,bev=bev)
def line(ic,x0,y0,x1,y1,w,ramp,base=.55,gain=.4,m='ln'):
    L=max(abs(x1-x0),abs(y1-y0),1); pts=set()
    for t in range(L+1):
        x=round(x0+(x1-x0)*t/L); y=round(y0+(y1-y0)*t/L)
        for dx in range(w):
            for dy in range(w): pts.add((x+dx-w//2,y+dy-w//2))
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    fill(ic,lambda x,y:(x,y) in pts,(min(xs),min(ys),max(xs),max(ys)),ramp,base,gain,m)
def disk(ic,cx,cy,r,ramp,base=.5,gain=.7,m='disk',bev=True):
    fill(ic,lambda x,y:(x-cx)**2+(y-cy)**2<=r*r+r*.6,(cx-r,cy-r,cx+r,cy+r),ramp,base,gain,m,bev)
def ring(ic,cx,cy,r0,r1,ramp,base=.5,gain=.6,m='ring'):
    fill(ic,lambda x,y:r0*r0<=(x-cx)**2+(y-cy)**2<=r1*r1+r1*.6,(cx-r1,cy-r1,cx+r1,cy+r1),ramp,base,gain,m)
def px(ic,x,y,ramp,i,m='d'): ic.put(x,y,R[ramp][i],m)
def cab(ic,x0,y0,x1,y1,ramp='rack',base=.45,m='cab'):
    box(ic,x0,y0,x1,y1,ramp,base,.5,m)
def rim_again(ic,metal):
    """repaint the plaque rim over the pictogram so every emblem sits inset in the field (same masks as build.plaque)"""
    outer=lambda x,y: 22<=x<=103 and 22<=y<=103 and (x-22)+(y-22)>=14 and (103-x)+(y-22)>=14 and (x-22)+(103-y)>=14 and (103-x)+(103-y)>=14
    inner=lambda x,y: 27<=x<=98 and 27<=y<=98 and (x-27)+(y-27)>=12 and (98-x)+(y-27)>=12 and (x-27)+(98-y)>=12 and (98-x)+(98-y)>=12
    fill(ic,lambda x,y: outer(x,y) and not inner(x,y),(22,22,103,103),metal,.55,.7,'rim')
def clip(ic):
    """nothing of the pictogram may leave the plaque: reset anything outside the outer octagon to ground"""
    from cpukit import BG
    for y in range(128):
        for x in range(128):
            if not (22<=x<=103 and 22<=y<=103 and (x-22)+(y-22)>=14 and (103-x)+(y-22)>=14 and (x-22)+(103-y)>=14 and (103-x)+(103-y)>=14):
                if ic.px[y][x]!=BG: ic.px[y][x]=BG; ic.m[y][x]=None; ic.clipped=getattr(ic,'clipped',0)+1
def badge(metal,fn,seed):
    ic=Icon((22,22,103,103)); plaque(ic,metal); fn(ic); clip(ic); rim_again(ic,metal);
    if getattr(ic,'clipped',0): print('CLIPPED',seed,ic.clipped)
    ic.finish(seed); return ic

# ---------------- compute records ----------------
def chippewa1(ic):          # Cray-1 style: segmented column on an upholstered bench ring
    box(ic,44,33,82,37,'char',.5,.4,'cap')
    box(ic,44,38,82,74,'silver',.55,.6,'col')
    for x in range(48,82,5): box(ic,x,38,x,74,'silver',.15,.1,'seam',bev=False)
    box(ic,36,75,90,88,'brown',.55,.6,'bench',rad=3)
    box(ic,37,80,89,80,'brown',.2,.1,'stitch',bev=False)
    for x in (52,72): box(ic,x,76,x,87,'brown',.25,.1,'stitch',bev=False)
def gigaflop(ic):           # Cray-2 style: red C-bank, open core with a bubbling coolant column, green plinth
    box(ic,33,36,51,82,'crayred',.55,.6,'wingL'); box(ic,75,36,93,82,'crayred',.40,.6,'wingR')
    box(ic,52,38,74,82,'rack',.35,.4,'core')
    box(ic,57,40,69,80,'glassc',.45,.5,'tube')
    for i,(x,y) in enumerate(((60,74),(64,68),(61,61),(66,55),(62,49),(65,44),(59,66))):
        px(ic,x,y,'glassc',4); px(ic,x+1,y,'glassc',3)
    for x in range(36,51,4): box(ic,x,40,x,80,'crayred',.15,.1,'seam',bev=False)
    for x in range(78,93,4): box(ic,x,40,x,80,'crayred',.10,.1,'seam',bev=False)
    box(ic,31,83,95,89,'green',.5,.5,'plinth')
def asci_red(ic):           # rows of low grey cabinets (back row darker) with tiny red status lamps
    for i,x in enumerate(range(32,94,16)):
        box(ic,x,40,x+13,50,'cergrey',.25,.4,'back')
    for i,x in enumerate(range(32,94,16)):
        box(ic,x,51,x+13,86,'cergrey',.55,.55,'front')
        for y in range(56,82,4): box(ic,x+3,y,x+10,y,'cergrey',.15,.1,'vent',bev=False)
        px(ic,x+11,54,'bad',3); px(ic,x+11,55,'bad',1)
R['espale']=[(70,124,128),(104,162,164),(142,196,194),(180,220,214),(210,236,228)]
R['esteal']=[(26,74,80),(40,104,108),(60,136,138),(90,168,166),(130,196,190)]
R['esperi']=[(52,56,92),(78,84,126),(110,116,158),(146,152,190),(184,188,216)]
R['esgrey']=[(96,96,110),(132,132,146),(166,166,178),(196,196,206),(222,220,226)]
R['esstr']=[(130,128,100),(166,164,130),(198,196,160),(222,220,188)]
R['reddot']=[(90,18,22),(140,28,30),(186,46,42),(220,84,70)]
R['rrgrey']=[(34,36,42),(52,54,62),(74,76,84),(100,102,110),(132,134,140)]
def earth_sim(ic):          # 2002 Earth Simulator: rows of periwinkle cabinets, end faces with a big red disc + striped band (photo-confirmed)
    box(ic,29,88,97,93,'rack',.3,.4,'plinth')
    # back row (hall), periwinkle, red dots
    for x in range(31,95,11):
        box(ic,x,34,x+10,50,'esperi',.3,.4,'back')
        px(ic,x+5,40,'reddot',2,'dot')
    # front row end faces: periwinkle / grey stripe / periwinkle, big red disc in a pale ring, dark plinth
    for i,x in enumerate((30,47,64,81)):
        box(ic,x,48,x+16,87,'esperi',.5,.5,'endface')
        box(ic,x+10,48,x+13,87,'esstr',.55,.4,'stripe',bev=False)
        ring(ic,x+11,64,5,7,'esgrey',.7,.4,'diskring')
        disk(ic,x+11,64,4,'reddot',.6,.5,'disc')
        box(ic,x,85,x+16,87,'rack',.3,.3,'base',bev=False)
def roadrunner(ic):         # Roadrunner: black racks; open bays show stacked units, each with two round fan grilles and blue LEDs
    for x in range(31,95,17):
        box(ic,x,34,x+15,88,'rack',.45,.5,'frame')
        for y in range(38,84,9):
            box(ic,x+2,y,x+13,y+7,'rrgrey',.4,.4,'unit')
            for cx in (x+7,x+11):
                disk(ic,cx,y+4,2,'rack',.25,.3,'fan',bev=False)
                px(ic,cx,y+4,'rrgrey',4,'hub')
            px(ic,x+3,y+2,'cell',4,'led'); px(ic,x+3,y+5,'cell',3,'led')

def summit(ic):             # black racks under a yellow cable tray, end panel with abstract blue peaks
    box(ic,30,32,93,36,'ylw',.6,.4,'tray')
    for x in range(30,93,8): px(ic,x,37,'ylw',1,'hanger'); px(ic,x,38,'ylw',1,'hanger')
    for x in range(48,92,15):
        cab(ic,x,40,x+13,88)
        for y in range(44,86,6): box(ic,x+2,y,x+11,y,'rack',.7,.1,'grille',bev=False)
    cab(ic,32,40,46,88,'rack',.55,'end')
    pk=lambda x,y: 32<=x<=46 and 60<=y<=88 and y>=88-2*(14-abs(x-39))*1.0
    fill(ic,pk,(32,60,46,88),'cell',.55,.6,'peak')
    pk2=lambda x,y: 32<=x<=46 and 70<=y<=88 and y>=88-1.4*(9-abs(x-43))
    fill(ic,pk2,(32,70,46,88),'silver',.7,.4,'peak2')
def frontier(ic):           # wide dark cabinets with vertical blue light strips, red diagonal accent panel
    for x in range(30,90,16):
        cab(ic,x,34,x+14,88,'rack',.4)
        box(ic,x+3,38,x+4,84,'cell',.75,.3,'strip',bev=False)
        box(ic,x+10,38,x+11,84,'cell',.6,.3,'strip',bev=False)
    line(ic,34,84,44,40,3,'bad',.6,.3,'accent')
# ---------------- timeline ----------------
def time_prestige(ic):      # First Investor: leather briefcase with gold clasps
    box(ic,54,40,72,44,'brown',.3,.4,'handle',rad=2); box(ic,58,44,68,49,'field',.3,.1,'hole',bev=False)
    box(ic,32,48,94,86,'brown',.55,.6,'case',rad=3)
    box(ic,33,60,93,61,'brown',.2,.1,'lid',bev=False)
    box(ic,42,56,47,64,'gold',.65,.4,'clasp'); box(ic,79,56,84,64,'gold',.55,.4,'clasp')
    for x in (40,86): box(ic,x,49,x+1,85,'brown',.3,.1,'strap',bev=False)
def time_board(ic):         # Full Board: five chair backs behind a boardroom table
    for i,x in enumerate(range(32,92,12)):
        box(ic,x,46,x+9,70,'cerpur' if i%2 else 'cerdk',.5,.6,'chair',rad=2)
    box(ic,28,70,97,76,'wood',.6,.6,'top')
    box(ic,33,77,37,92,'wood',.35,.4,'leg'); box(ic,88,77,92,92,'wood',.3,.4,'leg')
    box(ic,40,77,85,80,'wood',.25,.3,'apron')
def time_fork(ic):          # Collapse: a circuit-trace timeline splitting into two branches
    line(ic,32,64,58,64,5,'gold',.6,.3,'trunk')
    line(ic,58,64,88,40,5,'gold',.6,.3,'branch'); line(ic,58,64,88,88,5,'gold',.45,.3,'branch')
    disk(ic,58,64,6,'silver',.6,.6,'node')
    disk(ic,88,40,6,'cyan',.65,.6,'endA'); disk(ic,88,88,6,'amber',.6,.6,'endB')
    disk(ic,33,64,4,'gold',.7,.5,'start')
def time_lab(ic):           # Specialty: flask and test tube with two different reagents
    fl=lambda x,y: (36<=y<=88) and ((y<58 and 47<=x<=55) or (y>=58 and abs(x-51)<=4+(y-58)*0.62))
    fill(ic,fl,(30,36,72,88),'glassc',.55,.55,'flask')
    lq=lambda x,y: fl(x,y) and y>=70 and abs(x-51)<=3+(y-58)*0.62
    fill(ic,lq,(30,70,72,88),'ok',.55,.5,'liq')
    box(ic,46,34,56,37,'silver',.55,.4,'lip')
    box(ic,72,38,84,88,'glassc',.55,.5,'tube',rad=5)
    box(ic,74,62,82,86,'cerpur',.6,.5,'liq2',rad=3)
    box(ic,70,36,86,39,'silver',.55,.4,'lip')
def time_streak(ic):        # Fortnight: calendar page with all fourteen day boxes ticked (no numerals)
    box(ic,32,40,94,90,'hull',.6,.5,'page')
    box(ic,32,36,94,46,'crayred',.55,.5,'bind')
    for x in (44,82): box(ic,x,32,x+3,40,'silver',.6,.4,'ringc',rad=1)
    for row in range(2):
        for col in range(7):
            x=36+col*8; y=54+row*16
            box(ic,x,y,x+6,y+11,'ok',.55,.4,'day')
# ---------------- challenges ----------------
def ch_glass(ic):           # Glass Ceiling: a glowing vacuum tube pushing into a cracked glass pane
    box(ic,30,34,96,40,'glassc',.6,.5,'pane')
    for (x0,y0,x1,y1) in ((63,40,59,36),(59,36,61,34),(63,40,68,37),(68,37,71,34),(63,40,54,38),(68,37,76,39)):
        L=max(abs(x1-x0),abs(y1-y0))
        for t in range(L+1): px(ic,round(x0+(x1-x0)*t/L),round(y0+(y1-y0)*t/L),'rack',0,'crack')
    fill(ic,lambda x,y:(42<=y<=82) and ((x-63)**2/100+(max(0,52-y))**2/100<=1.0 if y<52 else abs(x-63)<=10),(52,42,74,82),'glassc',.45,.5,'bulb')
    box(ic,58,52,68,72,'rack',.4,.4,'plate')
    box(ic,61,56,65,68,'amber',.7,.4,'glow')
    box(ic,54,83,72,90,'char',.5,.4,'base')
    for x in (57,62,67): box(ic,x,91,x+1,94,'silver',.5,.2,'pin',bev=False)
def ch_noboss(ic):          # No Bosses: an empty executive chair inside a prohibition ring
    box(ic,52,38,74,66,'cerdk',.55,.6,'back',rad=4)
    box(ic,48,66,78,72,'cerdk',.4,.5,'seat',rad=2)
    box(ic,61,73,65,82,'silver',.5,.4,'post')
    line(ic,48,86,78,86,3,'silver',.5,.3,'feet')
    ring(ic,63,63,26,30,'bad',.6,.5,'ring')
    line(ic,44,44,82,82,5,'bad',.55,.4,'slash')
def ch_speed(ic):           # Speedrun: stopwatch with motion lines
    box(ic,60,30,66,35,'silver',.6,.4,'crown'); box(ic,57,35,69,38,'silver',.45,.4,'crown2')
    disk(ic,66,64,24,'silver',.55,.6,'bezel')
    disk(ic,66,64,19,'hull',.6,.4,'face')
    for a in range(0,360,30):
        r=math.radians(a); px(ic,int(round(66+16*math.cos(r))),int(round(64+16*math.sin(r))),'rack',1,'tick')
    line(ic,66,64,66,50,2,'rack',.3,.2,'hand'); line(ic,66,64,76,70,2,'bad',.5,.2,'hand2')
    for y,x0 in ((52,30),(62,28),(72,32)): line(ic,x0,y,x0+10,y,2,'cyan',.6,.3,'speed')
# ---------------- mega-projects ----------------
def pr_cable(ic):           # Transcontinental cable cross-section: armour strands, jute, insulation, copper core
    for k in range(16):
        a=2*math.pi*k/16; disk(ic,int(round(63+24*math.cos(a))),int(round(63+24*math.sin(a))),4,'silver',.55,.6,'armour')
    disk(ic,63,63,19,'wood',.5,.6,'jute')
    disk(ic,63,63,13,'rack',.4,.5,'gutta')
    disk(ic,63,63,7,'ofcu',.6,.6,'core')
def pr_mainframe(ic):       # National Mainframe: cabinet with twin tape reels and a lamp panel
    box(ic,34,32,92,92,'cergrey',.55,.55,'cab')
    box(ic,38,36,88,60,'rack',.3,.3,'window')
    for cx in (50,76):
        disk(ic,cx,48,10,'char',.5,.5,'reel'); disk(ic,cx,48,3,'silver',.6,.4,'hub')
    box(ic,38,64,88,72,'char',.35,.3,'panel')
    for i,x in enumerate(range(41,87,4)): px(ic,x,68,['amber','ok','bad','cell'][i%4],3,'lamp')
    box(ic,38,76,88,88,'cergrey',.4,.4,'door')
    box(ic,62,76,63,88,'cergrey',.15,.1,'doorseam',bev=False)
def pr_orbital(ic):         # Orbital Array: gold-foil bus with a quantum chip core, two blue solar wings, dish
    box(ic,30,52,49,74,'cell',.5,.6,'wingL'); box(ic,77,52,96,74,'cell',.45,.6,'wingR')
    for x in range(33,49,4): box(ic,x,53,x,73,'silver',.35,.1,'wg',bev=False)
    for x in range(80,96,4): box(ic,x,53,x,73,'silver',.3,.1,'wg',bev=False)
    box(ic,50,62,53,64,'silver',.5,.3,'boom'); box(ic,73,62,76,64,'silver',.4,.3,'boom')
    box(ic,54,46,72,80,'gold',.55,.6,'bus'); ic.grain('bus','gold','orb',5)
    box(ic,58,55,68,66,'rack',.35,.3,'chip')
    for (x,y) in ((60,57),(63,57),(66,57),(60,60),(66,60),(60,63),(63,63),(66,63)): px(ic,x,y,'cyan',4,'qubit')
    box(ic,61,36,65,45,'silver',.5,.3,'mast'); box(ic,55,32,71,36,'hull',.6,.4,'dish',rad=2)
# ---------------- materials / history ----------------
def materials_sold(ic):     # Commodities desk: trading screen with candlesticks rising
    box(ic,30,34,96,80,'char',.45,.5,'bezel')
    box(ic,34,38,92,76,'rack',.2,.2,'screen')
    sticks=[(38,66,72,'bad'),(46,62,70,'ok'),(54,64,72,'bad'),(62,56,66,'ok'),(70,50,62,'ok'),(78,46,58,'bad'),(86,42,54,'ok')]
    for x,y0,y1,c in sticks:
        box(ic,x,y0-3,x,y1+3,c,.3,.1,'wick',bev=False); box(ic,x-2,y0,x+2,y1,c,.6,.3,'body')
    box(ic,58,81,68,86,'char',.4,.3,'neck'); box(ic,46,87,80,91,'char',.5,.4,'foot')
def recalls_all(ic):        # Quality control: chip under a magnifier with a green tick
    box(ic,34,46,70,82,'rack',.45,.5,'chip')
    for y in range(49,80,4): px(ic,33,y,'silver',3,'pin'); px(ic,32,y,'silver',2,'pin'); px(ic,71,y,'silver',3,'pin'); px(ic,72,y,'silver',2,'pin')
    box(ic,40,52,64,76,'rack',.7,.2,'die')
    line(ic,44,64,50,70,3,'ok',.7,.3,'tick'); line(ic,50,70,61,56,3,'ok',.7,.3,'tick')
    line(ic,80,70,92,86,4,'wood',.5,.4,'handle')
    ring(ic,72,58,10,14,'silver',.6,.6,'lensring')
    fill(ic,lambda x,y:(x-72)**2+(y-58)**2<100,(62,48,82,68),'glassc',.55,.4,'lens',bev=False)
def shortages_all(ic):      # Supply chain veteran: corrugated shipping container with a chip-crate door emblem
    box(ic,28,44,98,86,'ctnr',.55,.6,'ctnr')
    for x in range(31,97,4): box(ic,x,46,x,84,'ctnr',.2,.1,'corr',bev=False)
    for x in (70,84): box(ic,x,46,x+1,84,'silver',.5,.2,'bar',bev=False)
    box(ic,40,56,58,74,'rack',.4,.4,'emb')
    for y in (59,63,67,71): px(ic,39,y,'silver',3,'embpin'); px(ic,59,y,'silver',3,'embpin')
    box(ic,45,61,53,69,'silver',.6,.3,'embdie')
    box(ic,28,87,98,91,'char',.4,.4,'pallet')
# ---------------- museum emblems ----------------
def room_upgrades(ic):      # Server upgrades: core-memory plane + a server CPU with heat-spreader
    box(ic,30,34,76,78,'wood',.45,.5,'frame')
    box(ic,34,38,72,74,'pcb',.3,.3,'plane')
    for x in range(36,72,4): box(ic,x,38,x,74,'gold',.35,.1,'wire',bev=False)
    for y in range(40,74,4): box(ic,34,y,72,y,'gold',.3,.1,'wire',bev=False)
    for y in range(40,74,4):
        for x in range(36,72,4): px(ic,x,y,'rack',1,'core'); px(ic,x+1,y,'rack',3,'core')
    box(ic,62,60,94,92,'pcb',.4,.5,'sub')
    box(ic,66,64,90,88,'ihs',.55,.6,'ihs')
def room_plant(ic):         # Power & cooling: big fan grille + UPS battery block with charge bars
    disk(ic,50,56,21,'char',.45,.6,'fanframe')
    disk(ic,50,56,17,'rack',.3,.3,'fanhole',bev=False)
    for k in range(5):
        a=2*math.pi*k/5+0.3
        line(ic,50,56,int(round(50+14*math.cos(a))),int(round(56+14*math.sin(a))),4,'silver',.55,.4,'blade')
    disk(ic,50,56,5,'silver',.65,.5,'hub')
    box(ic,70,60,96,92,'cergrey',.5,.55,'ups')
    box(ic,74,64,92,72,'rack',.25,.2,'meter')
    for i,x in enumerate(range(76,91,4)): box(ic,x,66,x+2,70,'ok',.6,.3,'bar')
    for y in (78,83,88): box(ic,74,y,92,y+1,'cergrey',.2,.1,'vent',bev=False)

B=[('compute-chippewa1','bronze',chippewa1),('compute-gigaflop','bronze',gigaflop),('compute-asci-red','silver',asci_red),
   ('compute-earth-sim','silver',earth_sim),('compute-roadrunner','gold',roadrunner),('compute-summit','gold',summit),('compute-frontier','plat',frontier),
   ('time-prestige','silver',time_prestige),('time-board','silver',time_board),('time-fork','silver',time_fork),('time-lab','silver',time_lab),('time-streak','silver',time_streak),
   ('ch-glass','silver',ch_glass),('ch-noboss','silver',ch_noboss),('ch-speed','silver',ch_speed),
   ('pr-cable','gold',pr_cable),('pr-mainframe','gold',pr_mainframe),('pr-orbital','gold',pr_orbital),
   ('materials-sold','silver',materials_sold),('recalls-all','silver',recalls_all),('shortages-all','silver',shortages_all),
   ('room-upgrades','silver',room_upgrades),('room-plant','silver',room_plant)]
if __name__=='__main__':
    if len(sys.argv)<2: sys.exit('usage: python3 %s <output dir outside public/> (writes the approved bytes; never point it at public/icons)' % os.path.basename(__file__))
    out=out_dir(sys.argv[1])
    os.makedirs(out,exist_ok=True)
    for n,metal,fn in B: k=save_guarded(badge(metal,fn,n),os.path.join(out,'badge-'+n+'.png')); print(n,k)
