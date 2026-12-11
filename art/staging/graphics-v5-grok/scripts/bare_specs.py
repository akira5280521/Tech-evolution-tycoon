"""Measured bare-board specs (polish pass v2). Coordinates are in tenths of the GRIDDED reference photo
(refs/grid_N.png, refs/bare_refs.json); 'board' is the PCB body box in the same units, and everything is mapped
onto the card box by bare.py. Items: (kind, x0,y0,x1,y1, *args)."""
B={}
B['v-vdm1']=dict(pcb='dkgreen',board=(.2,1.4,9.9,8.4),items=[
 ('dipgrid',.4,2.2,8.0,7.5,8,8),('hs',8.3,1.5,9.6,3.8),('ribbon',.5,7.5,5.5,8.3),('caps',.5,1.8,8.0,7.4,'red',22),
 ('cap',6.1,4.0,6.7,4.3,'yellow'),('xtal',4.0,1.5,4.5,1.9),('dip',1.0,1.6,2.0,2.0,'blue')])
B['v-dazzler']=dict(pcb='green',board=(.3,1.2,9.6,8.0),items=[
 ('plate',8.6,1.1,9.6,8.0),('rows',.8,3.0,8.4,7.3,5,8),('dip',.8,1.6,2.4,2.2),('dip',4.0,1.6,5.4,2.0),('ribbon',4.0,8.0,4.5,8.6),('chamfer',)])
B['v-videoterm']=dict(pcb='olive',board=(0,.4,10,8.8),items=[
 ('dipcol',.2,1.0,2.2,8.4,2,6),('dipcol',6.8,1.0,9.8,7.6,2,6),('chip',2.5,4.8,5.3,5.4),('label',5.3,1.5,6.4,2.3,'yellow'),
 ('label',5.7,4.9,6.3,7.7,'yellow'),('xtal',8.9,5.3,9.5,5.8),('dipcol',2.4,1.0,5.0,4.2,3,3),('dipcol',2.4,6.0,5.4,8.2,3,2)])
B['v-cga']=dict(pcb='brown',board=(.3,1.2,9.0,8.1),items=[
 ('rows',.6,1.5,8.7,2.2,1,16),('rows',.6,2.6,8.7,4.4,2,16),('rows',.6,6.0,8.7,7.8,2,16),('rows',.6,4.9,5.6,5.6,1,9),
 ('chip',6.0,4.6,7.3,5.2),('xtal',7.6,4.7,8.1,5.1),('conn',8.5,3.2,9.0,4.2,'steel'),('conn',8.6,5.2,9.0,5.6,'yellow')])
B['v-mda']=dict(pcb='pale',board=(.3,.6,9.4,7.8),items=[
 ('rows',.6,1.0,8.7,2.0,1,17),('rows',2.0,2.5,8.5,3.3,1,12),('rows',.5,5.6,8.5,7.5,2,16),('rows',.6,2.5,1.8,3.3,1,2),
 ('chip',5.0,4.0,6.0,4.4),('xtal',.3,3.6,.9,4.2),('conn',9.0,.8,9.4,7.4,'orange'),('fing',6.8,9.0)])
B['v-herc']=dict(pcb='olive',board=(.2,.1,8.8,7.4),items=[
 ('chip',2.0,1.5,3.9,4.0,'plcc'),('chip',4.0,4.2,6.0,4.8),('dipcol',.3,.5,1.9,7.0,1,8),('rows',4.2,.7,7.4,4.0,4,3),
 ('xtal',4.9,5.0,5.9,5.9),('label',6.7,.1,8.0,.6,'red'),('label',2.4,.1,3.4,.5,'white'),('label',8.0,4.6,8.7,5.9,'brown'),
 ('rows',2.0,5.0,4.7,6.8,2,2),('conn',8.4,1.0,8.8,3.0,'steel'),('fing',2.0,7.3)])
B['v-colorplus']=dict(pcb='blue',board=(.5,.6,9.3,4.7),items=[
 ('rows',.9,1.0,8.8,4.3,4,9),('hdr',3.0,.6,5.5,.85),('conn',8.9,1.0,9.3,2.2,'steel'),('chip',3.6,.95,4.0,1.4,'cer'),('fing',6.8,8.9)])
B['v-ega']=dict(pcb='dark',board=(.1,.3,9.4,8.1),items=[
 ('rows',.5,.5,9.0,1.5,1,16),('rows',1.0,1.7,8.0,3.7,2,12),('chip',2.0,4.5,3.8,5.0),('chip',4.6,4.5,5.6,5.0),('rows',.8,5.8,8.6,7.6,2,14),
 ('hdr',.1,.6,.4,8.0,'blue'),('conn',9.0,3.0,9.4,4.4,'yellow'),('conn',9.0,5.0,9.4,6.6,'steel'),('label',7.0,7.2,7.9,7.5,'white'),('fing',6.3,9.0)])
B['v-vga']=dict(pcb='dark',board=(.1,1.8,9.4,7.2),items=[
 ('rows',.4,2.5,4.0,3.5,1,6),('rows',2.0,5.0,4.0,6.6,2,3),('rows',6.0,5.0,8.6,6.6,2,4),('rows',6.0,2.3,7.4,3.3,1,2),
 ('chip',4.6,4.2,5.8,6.4,'cer'),('chip',1.1,4.4,1.9,5.4,'cer'),('stripes',4.0,3.5,4.4,6.8,'red'),('chip',7.6,3.5,8.2,4.2,'gold'),
 ('xtal',5.7,2.3,6.2,2.8),('conn',8.9,4.0,9.4,6.0,'vga'),('fing',6.8,8.8)])
B['v-et4000']=dict(pcb='green',board=(1.7,3.2,8.9,8.0),items=[
 ('chip',4.9,5.2,6.3,6.9),('rows',2.2,3.8,4.6,6.3,4,2),('chip',2.4,6.6,3.9,7.2),('label',7.0,6.9,8.4,7.5,'white'),
 ('rows',7.3,3.4,8.6,4.8,2,1),('hdr',5.0,3.3,6.4,3.6),('chip',7.4,5.0,8.6,6.5),('dot',3.0,4.2,3.4,4.7,'lime'),
 ('conn',1.7,4.8,2.1,6.0,'vga'),('fing',3.3,5.7),('fing',5.9,7.3)])
B['v-r4000']=dict(pcb='dkgreen',board=(1.0,3.3,8.9,7.7),items=[
 ('rows',1.1,3.4,3.6,6.0,3,2),('chip',3.7,3.4,4.6,4.6),('label',5.6,4.6,6.5,5.8,'white'),('xtal',3.0,5.9,3.8,6.6),
 ('label',8.0,3.7,8.4,4.4,'red'),('conn',8.3,4.4,8.9,5.8,'steel'),('hdr',6.9,3.3,8.3,3.5),('chip',7.0,4.0,7.6,4.6),
 ('rows',1.1,6.6,3.0,7.4,1,2),('rows',5.0,6.0,8.0,7.4,1,4),('fing',2.7,4.2),('fing',4.4,8.2)])
# v-928: the manifest photo is the SOLDER side; component side INFERRED by mirroring it left-right (bracket left).
B['v-928']=dict(pcb='green',board=(0,0,9.9,9.0),mirror=True,items=[
 ('chip',4.2,.6,7.2,4.6,'plcc'),('rows',1.0,5.6,9.4,8.0,2,9),('rows',7.6,.8,9.4,4.6,3,1),('rows',.6,1.0,3.6,4.0,2,2),
 ('fing',1.4,4.6),('fing',7.0,9.6)])
B['v-millennium']=dict(pcb='green',board=(1.0,.4,9.9,7.9),items=[
 ('hdr',5.5,.5,9.6,1.3,'beige'),('chip',4.2,4.5,5.8,7.2),('chip',2.4,1.6,3.6,3.2),('rows',6.6,2.0,9.6,3.2,1,3),('rows',6.6,4.6,9.4,6.0,1,3),
 ('chip',3.8,1.8,4.6,2.6),('conn',1.0,2.4,1.4,4.0,'black'),('conn',1.0,5.0,1.4,6.6,'vga'),('fing',2.3,2.9),('fing',3.1,6.7)])
B['v-virge']=dict(pcb='green',board=(1.0,.4,9.6,7.6),items=[
 ('label',1.1,2.5,1.5,5.8,'white'),('hdr',1.2,.5,3.0,1.0),('chip',4.0,3.9,5.4,6.0),('rows',5.5,.8,9.4,2.8,1,4),('rows',6.5,3.4,8.0,6.0,1,2),
 ('label',8.4,3.7,9.2,5.3,'lime'),('conn',1.0,5.0,1.3,7.0,'vga'),('fing',2.8,3.6),('fing',3.8,7.2)])
B['a-righteous']=dict(pcb='green',board=(.6,.4,9.4,8.0),items=[
 ('conn',.6,1.2,1.0,2.9,'vga'),('conn',.6,3.6,1.0,5.0,'black'),('conn',.6,5.4,1.0,6.8,'black'),('label',2.0,1.6,3.0,3.4,'white'),
 ('chip',4.1,1.2,5.5,3.6),('chip',4.1,4.4,5.5,7.0),('dipcol',7.4,.6,8.8,7.0,1,8),('dipcol',5.8,1.0,6.6,2.8,1,3),('label',1.5,6.0,2.3,6.6,'white'),
 ('fing',2.4,3.0),('fing',3.2,6.4)])
B['v-verite']=dict(pcb='dark',board=(.5,0,9.6,7.5),items=[
 ('chip',4.3,4.6,5.6,6.3,'cer'),('rows',6.5,1.0,9.2,6.0,4,2),('chip',2.5,1.9,3.5,2.9),('chip',3.8,1.4,4.6,2.2),('conn',.6,1.0,1.1,2.8,'vga'),
 ('dot',2.6,5.4,3.0,5.8,'orange'),('fing',2.8,3.3),('fing',3.5,7.0)])
B['a-monster']=dict(pcb='green',board=(2.7,3.7,9.8,8.8),items=[
 ('conn',2.7,4.8,3.1,6.0,'vga'),('conn',2.7,6.4,3.1,7.6,'black'),('chip',5.0,4.6,6.3,5.8),('chip',5.0,6.3,6.3,7.6),('chip',3.5,5.0,4.5,6.0),
 ('rows',6.8,4.4,9.6,5.8,1,4),('rows',6.8,6.4,9.6,7.7,1,4),('label',3.4,4.0,5.0,4.35,'white'),('fing',4.4,4.9),('fing',5.1,7.8)])
B['a-apoc3d']=dict(pcb='dark',board=(.9,2.5,9.6,7.8),items=[
 ('panel',1.0,3.0,4.2,7.4,'olive'),('chip',5.0,4.0,6.9,6.6),('chip',8.0,2.8,9.5,4.3),('chip',8.0,5.6,9.5,7.2),('chip',2.6,3.0,3.2,3.6),
 ('dot',1.6,4.8,2.2,5.4,'black'),('label',2.2,4.4,2.6,6.0,'white'),('fing',3.8,4.6),('fing',4.8,8.6)])
B['v-ragepro']=dict(pcb='lgreen',board=(.6,1.8,9.5,8.4),items=[
 ('hdr',2.8,2.2,6.6,2.5),('chip',5.4,4.8,6.8,6.4),('chip',6.2,2.4,7.2,3.4,'plcc'),('chip',8.0,2.4,9.2,3.6),('chip',8.0,4.6,9.2,6.2),
 ('rows',2.0,6.6,5.0,7.4,1,4),('conn',.6,5.2,1.4,6.8,'black'),('xtal',4.6,3.4,5.0,3.8),('fing',3.9,6.3),('fing',6.5,7.9)])
B['a-m3d']=dict(pcb='teal',board=(2.0,2.8,9.6,8.0),items=[
 ('chip',4.5,4.2,6.8,6.6),('label',2.1,4.6,2.6,7.6,'white'),('chip',8.6,4.0,9.4,5.3),('chip',8.6,5.6,9.4,6.8),('dot',3.0,5.0,3.6,5.6,'lime'),
 ('rows',3.0,3.2,4.4,3.8,1,2),('fing',3.4,4.2),('fing',4.4,9.4)])
B['v-riva128']=dict(pcb='green',board=(.6,.2,9.9,7.8),items=[
 ('hdr',1.6,.4,3.8,.8),('label',.9,1.5,1.6,2.2,'orange'),('chip',3.8,1.0,5.4,2.4),('chip',5.8,1.0,7.4,2.4),('chip',4.7,4.0,6.1,5.8),
 ('chip',2.0,2.8,3.0,4.2),('chip',7.8,3.6,8.8,5.0),('label',7.8,1.8,9.2,2.2,'white'),('chip',8.4,6.8,9.0,7.4),
 ('conn',.7,5.8,1.3,7.6,'vga'),('fing',2.6,4.0),('fing',4.2,7.4)])
B['a-apocalypse']=dict(pcb='green',board=(1.4,2.2,9.0,7.4),items=[
 ('xtal',2.8,2.4,3.8,3.1),('chip',5.0,3.8,6.6,6.0),('chip',7.6,2.6,8.8,3.8),('chip',7.6,5.0,8.8,6.4),('reg',2.6,4.8,3.2,5.8),
 ('dot',8.6,4.0,9.0,4.6,'black'),('rows',3.6,6.4,7.2,7.0,1,4),('fing',4.2,4.8),('fing',5.0,8.6)])
# a-blaster2: manifest photo is the RETAIL BOX only; board INFERRED (Creative 3D Blaster Voodoo2 12 MB, 3 chips + 12 RAM).
B['a-blaster2']=dict(pcb='blue2',board=(0,0,10,10),items=[
 ('chip',1.6,1.4,3.4,4.0),('chip',1.6,5.4,3.4,8.0),('chip',3.8,5.4,5.6,8.0),('rows',6.0,1.0,9.6,4.0,2,4),('rows',6.0,5.4,9.6,8.4,2,2),
 ('conn',0,1.0,.4,3.6,'vga'),('conn',0,4.6,.4,7.2,'vga'),('xtal',4.0,1.6,4.8,2.4),('fing',2.8,3.6),('fing',3.8,7.4)])
B['v-tnt']=dict(pcb='green',board=(1.6,1.0,9.0,7.9),items=[
 ('hs',5.6,4.5,7.0,6.5),('rows',4.4,1.6,7.8,2.6,1,4),('dipcol',8.2,2.5,8.8,7.0,1,4),('chip',2.8,2.6,3.4,3.2),('xtal',7.4,5.0,7.8,5.4),
 ('conn',1.6,5.6,2.0,7.0,'vga'),('fing',4.9,6.6),('fing',6.8,8.6)])
B['a-voodoo2']=dict(pcb='green',board=(.6,2.2,10,8.0),items=[
 ('conn',.6,3.4,1.4,4.8,'vga'),('conn',.6,5.8,1.4,7.0,'black'),('chip',2.8,3.7,4.0,4.9),('chip',2.0,6.0,3.4,7.2),('chip',4.6,6.0,5.8,7.2),
 ('dipcol',6.2,2.6,9.6,7.4,3,4),('hdr',1.0,2.4,3.0,2.8),('label',4.6,5.0,5.8,5.3,'white'),('fing',2.4,3.0),('fing',3.2,6.6)])
# a-obsidian: photo is a 3/4 view; flattened by eye (daughterboard stacked over the top-right). INFERRED geometry.
B['a-obsidian']=dict(pcb='blue',board=(1.0,1.0,9.9,8.0),items=[
 ('panel',3.4,1.0,9.9,5.4,'black'),('rows',3.8,1.4,9.6,5.0,2,6,'gun'),('chip',4.0,5.8,5.4,7.0),('rows',5.8,5.8,8.0,7.0,1,3),
 ('conn',1.0,5.8,1.4,7.0,'black'),('fing',3.0,3.8),('fing',4.0,7.6)])
B['v-gf256']=dict(pcb='green',board=(1.9,3.3,7.3,8.0),items=[
 ('hdr',3.4,3.3,5.0,3.6),('fanhs',4.9,5.4,6.3,7.6,'lime'),('rows',5.4,3.8,6.6,4.8,1,2),('dipcol',6.6,4.2,7.2,7.8,1,4),
 ('rows',2.8,4.2,4.6,5.2,1,2),('stripes',4.0,6.4,4.8,6.6,'red'),('conn',1.9,6.6,2.4,7.6,'vga'),('fing',3.9,5.0),('fing',5.2,7.0)])
B['v-voodoo3']=dict(pcb='dkgreen',board=(1.0,1.2,9.4,8.0),items=[
 ('hs',4.6,3.6,8.6,7.8),('rows',3.6,1.6,8.4,2.6,1,4),('dipcol',8.8,2.0,9.3,7.6,1,6),('label',2.8,2.8,3.4,3.2,'white'),
 ('rows',2.0,4.0,4.2,6.6,3,2),('conn',1.0,1.8,1.6,3.8,'vga'),('fing',4.6,5.8),('fing',6.0,8.4)])

# v2 (Andrew, Dec 10 22:32): chips enlarged just enough to reach 3+ macro regions at 64 px (found by grow.py).
GROW={'v-ragepro':1.3,'v-riva128':1.25,'v-millennium':1.15,'v-verite':1.15,'a-blaster2':1.1}
for _k,_f in GROW.items():
    _it=[]
    for _x in B[_k]['items']:
        if _x[0]=='chip':
            t,u0,v0,u1,v1=_x[:5]; cu,cv=(u0+u1)/2,(v0+v1)/2; hw,hh=(u1-u0)/2*_f,(v1-v0)/2*_f
            _x=(t,round(cu-hw,2),round(cv-hh,2),round(cu+hw,2),round(cv+hh,2))+tuple(_x[5:])
        _it.append(_x)
    B[_k]['items']=_it
