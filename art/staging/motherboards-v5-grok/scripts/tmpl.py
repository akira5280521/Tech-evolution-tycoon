"""Board/system templates. Each returns a spec dict (ar, mm, pcb, items[, rot]) for mbkit.build.
Per-board numbers (colours, counts, positions) come from that board's own reference photo (specs.py)."""
def sbc(ar,pcb,banks,extra=(),mm=330,fingers=None,rot=0):
    it=[('chips',)+b for b in banks]+list(extra)
    if fingers: it.append(('blk',fingers[0],.94,fingers[1],.05,'gpin'))
    return dict(ar=ar,mm=mm,pcb=pcb,items=it,rot=rot)
def retro(ar,pcb,slots,sock,mem,extra=(),mm=300,rot=0,slot_area=(.04,.50,.62,.46),vert=False,keyd=()):
    """slots: list of ramp names (top->bottom); sock: (kind,u,v,s[,ramp]); mem: (u,v,w,h,n,ramp,vertical)"""
    it=[]; u,v,w,h=slot_area; n=len(slots)
    for i,c in enumerate(slots):
        if vert: it.append(('slot',u+i*w/n,v,w/n*.55,h,c))
        else: it.append(('slot',u,v+i*h/n,w,h/n*.55,c))
    k,su,sv,ss=sock[:4]; sr=sock[4] if len(sock)>4 else None
    sw=ss; sh=ss*ar
    if k=='zif': it.append(('zif',su,sv,sw,sh,sr))
    elif k=='cpu': it.append(('zif',su,sv,sw,sh,sr)); it.append(('blk',su+sw*.18,sv+sh*.15,sw*.6,sh*.62,sr or 'cer'))
    elif k=='slot1': it.append(('slot',su,sv,ss,.05*ar if not vert else .3,sr or 'slotk'))
    elif k=='fan': it.append(('zif',su,sv,sw,sh)); it.append(('hs',su+sw*.08,sv+sh*.08,sw*.84,sh*.84,sr or 'hsblk','fin'))
    mu,mv,mw,mh,mn,mr,mvert=mem
    for i in range(mn):
        if mvert: it.append(('slot',mu+i*mw/mn,mv,mw/mn*.6,mh,mr))
        else: it.append(('slot',mu,mv+i*mh/mn,mw,mh/mn*.6,mr))
    it+=list(extra)
    return dict(ar=ar,mm=mm,pcb=pcb,items=it,rot=rot)
def modern(pcb,sock='lga',form='atx',dimm=('slotk','slotg','slotk','slotg'),pcie=('slotk','x1','slotk','x1','slotk'),
           io='hsblk',vrm='hsblk',chip='hsblk',m2=1,armor=None,rot=0,extra=(),sockr=None,cpu=False,ar=None,style=None,acc=None,deco=None,kg=1.0):
    ar=ar or {'atx':.8,'matx':.92,'itx':1.0,'eatx':.9}[form]; mm={'atx':305,'matx':244,'itx':170,'eatx':330}[form]
    it=[]
    sx,sy,ss=(.30,.12,.25) if form!='itx' else (.30,.10,.32)
    if form=='itx': it.append(('io',.01,.02,.15,.50,io)); 
    else: it.append(('io',.01,.02,.16,.30,io))
    it.append(('hs',.19,.02,.40,.08,vrm,'fin'))
    if form!='itx': it.append(('hs',.19,.11,.08,.24,vrm,'fin'))
    sw=ss; sh=ss*ar
    if sock=='lga': it.append(('lga',sx,sy,sw,sh,None,*(['cpu'] if cpu else [])))
    elif sock=='am': it.append(('am',sx,sy,sw,sh,sockr or 'zif'))
    elif sock=='am5': it.append(('lga',sx,sy,sw,sh,None,*(['cpu'] if cpu else [])))
    elif sock=='tr4': it.append(('lga',sx-.04,sy-.02,sw+.08,sh+.08,None,'cpu'))
    elif sock=='zif': it.append(('zif',sx,sy,sw,sh,sockr))
    # dimms
    n=len(dimm)
    if form=='itx':
        for i,c in enumerate(dimm): it.append(('slot',.72+i*.09,.06,.05,.62,c))
    elif sock=='tr4':
        for i,c in enumerate(dimm[:n//2]): it.append(('slot',.08+i*.05,.04,.03,.36,c))
        for i,c in enumerate(dimm[n//2:]): it.append(('slot',.66+i*.05,.04,.03,.36,c))
    else:
        for i,c in enumerate(dimm): it.append(('slot',.63+i*.055,.04,.035,.38,c))
    it.append(('blk',.93,.14,.05,.15,'slotk'))   # 24-pin
    # expansion slots
    if form=='itx': ys=[.84]
    else:
        top=.47 if form!='matx' else .50; step=(.92-top)/max(1,len(pcie)) 
        ys=[top+i*step for i in range(len(pcie))]
    for y,c in zip(ys,pcie):
        if c=='x1': it.append(('slot',.08,y,.16,.035,'slotk'))
        elif c=='pci': it.append(('slot',.08,y,.55,.035,'slotw'))
        elif c=='-': pass
        else: it.append(('slot',.08,y,.62,.045,c))
    if m2 and form!='itx': it.append(('hs',.20,ys[0]-.07 if len(ys)>0 else .5,.40,.04,armor or chip,'plate'))
    if form=='itx': it.append(('hs',.20,.62,.40,.15,chip,'plate'))
    else: it.append(('hs',.68,.70 if form=='atx' else .74,.22,.16,chip,'plate'))
    if form!='itx': it.append(('batt',.82,.52,.07))
    A=armor or chip; n0=len(it); it0=it; it=[]
    if deco: it.append(('deco',0,0,1,1,pcb,deco))
    if style=='aorus': it+= [('armor',.30,.56,.66,.40,A,.25,acc),('armor',.01,.02,.18,.40,io,0,acc)]
    elif style=='rog': it+= [('armor',.01,.02,.18,.46,io,0,acc),('armor',.56,.60,.42,.36,A,.3,acc)]
    elif style=='msi': it+= [('armor',.06,.52,.60,.08,A,0,acc),('armor',.06,.74,.60,.08,A,0,None),('armor',.68,.56,.28,.36,chip,.4,acc)]
    elif style=='asrock': it+= [('armor',.01,.02,.20,.36,io,.0,acc),('armor',.62,.50,.36,.44,A,.5,acc)]
    elif style=='giga': it+= [('armor',.10,.50,.86,.46,A,.15,acc)]
    elif style=='strip': it+= [('armor',.01,.02,.16,.62,io,0,acc)]
    d=[x for x in it if x[0]=='deco']; arm=[x for x in it if x[0]!='deco']
    if style in('aorus','rog','asrock','giga','msi'): it0=[x for x in it0 if x[0]!='batt']   # coin cell sits under the armor
    it=d+it0[:3]+arm+it0[3:]+list(extra)
    return dict(ar=ar,mm=mm,pcb=pcb,items=it,rot=rot,kg=kg)
def kbd(ar,case,keys,cols=14,rows=5,acc=(),kr=(.06,.42,.88,.50),extra=(),space=True):
    it=[('keys',)+kr+(keys,cols,rows,list(acc))+(('space',) if space else ())]+list(extra)
    return dict(ar=ar,mm=None,pcb=case,items=it)
def aio(ar,case,scr='screen',sr=(.14,.08,.72,.50),extra=()):
    return dict(ar=ar,mm=None,pcb=case,items=[('blk',sr[0]-.04,sr[1]-.03,sr[2]+.08,sr[3]+.06,case),('screen',)+sr+(scr,2)]+list(extra))
def desk(ar,case,drives,extra=()):
    it=[]
    for (u,v,w,h,c) in drives: it.append(('blk',u,v,w,h,c)); it.append(('slot',u+w*.1,v+h*.4,w*.8,h*.18,'slotk'))
    return dict(ar=ar,mm=None,pcb=case,items=it+list(extra))

def modern2(pcb,form='atx',sock='lga',sx=.30,sy=.12,ss=.25,dimm=('slotk','slotg','slotk','slotg'),dside='R',
            io=('tall','hsblk'),vrm=('bar','hsblk'),rows='SxKxK',chip=('plate','hsblk'),accent=None,deco=None,
            ar=None,sockr=None,batt=True,extra=()):
    """Round 2 modern board: every piece is chosen from the board's own photo.
    io kinds: tall/short/L/split/fin/pipe/full/none; vrm: bar/block/wide/none
    rows (top->bottom): S steel x16, K black x16, R red x16, W white x16, x x1, m exposed M.2, M M.2 plate,
                        / slashed M.2 shield, g gap
    chip kinds: plate/slab/fin/stair/full/round/slash; accent: (where, ramp) where in io/edge/chip/slash/top"""
    ar=ar or {'atx':.8,'matx':.92,'itx':1.0,'eatx':.9}[form]; mm={'atx':305,'matx':244,'itx':170,'eatx':330}[form]
    it=[]; ik,ir=io; vk,vr=vrm; ck,cr=chip
    if deco: it+= [d for d in deco]
    # rear I/O cover
    if ik=='tall': it.append(('armor',.01,.02,.17,.44,ir,0,None))
    elif ik=='short': it.append(('armor',.01,.02,.15,.26,ir,0,None))
    elif ik=='L': it+= [('armor',.01,.02,.17,.40,ir,0,None),('armor',.17,.02,.40,.09,ir,0,None)]
    elif ik=='split': it+= [('armor',.01,.02,.15,.20,ir,0,None),('armor',.01,.25,.15,.16,ir,.3,None)]
    elif ik=='fin': it.append(('hs',.01,.02,.16,.38,ir,'fin'))
    elif ik=='pipe': it+= [('armor',.01,.02,.15,.34,ir,0,None),('hs',.03,.10,.30,.04,'hscu','pipe')]
    elif ik=='full': it.append(('armor',.01,.02,.20,.50,ir,.2,None))
    elif ik=='none': it.append(('io',.01,.04,.08,.30,'hsalu'))
    # top VRM
    if vk=='bar': it.append(('hs',.19,.02,.38,.07,vr,'fin'))
    elif vk=='block': it.append(('hs',.19,.02,.24,.10,vr,'fin'))
    elif vk=='wide': it.append(('armor',.17,.02,.44,.11,vr,0,None))
    elif vk=='left': it.append(('hs',.19,.10,.07,.26,vr,'fin'))
    sw=ss; sh=ss*ar
    if sock in('lga','am5'): it.append(('lga',sx,sy,sw,sh,None))
    elif sock=='am': it.append(('am',sx,sy,sw,sh,sockr or 'zif'))
    elif sock=='tr4': it.append(('lga',sx,sy,sw,sh,None,'cpu'))
    n=len(dimm)
    if dside=='R':
        for i,c in enumerate(dimm): it.append(('slot',.64+i*.06,.03,.038,.38,c))
    elif dside=='RR':   # itx pair at the right edge
        for i,c in enumerate(dimm): it.append(('slot',.76+i*.09,.05,.055,.62,c))
    elif dside=='LR':   # quad channel either side of TR4
        for i,c in enumerate(dimm[:n//2]): it.append(('slot',.06+i*.05,.04,.032,.38,c))
        for i,c in enumerate(dimm[n//2:]): it.append(('slot',.70+i*.05,.04,.032,.38,c))
    it.append(('blk',.94,.12,.04,.16,'slotk'))
    top=.50 if form!='itx' else .80; bot=.95; step=(bot-top)/max(1,len(rows))
    for i,c in enumerate(rows):
        y=top+i*step
        if c=='S': it.append(('armor',.06,y,.62,.05,'hsalu',0,None))
        elif c=='K': it.append(('slot',.06,y,.62,.04,'slotk'))
        elif c=='R': it.append(('slot',.06,y,.62,.04,'slotr'))
        elif c=='W': it.append(('slot',.06,y,.62,.04,'slotw'))
        elif c=='x': it.append(('slot',.06,y,.16,.035,'slotk'))
        elif c=='m': it+= [('slot',.12,y,.40,.02,'slotk'),('blk',.54,y-.005,.03,.03,'hsalu')]
        elif c=='M': it.append(('armor',.10,y-.01,.46,.045,cr if ck!='full' else 'hsalu',0,None))
        elif c=='/': it.append(('armor',.10,y-.01,.46,.05,cr,.15,None))
    if ck=='plate': it.append(('armor',.70,.70,.20,.16,cr,0,None))
    elif ck=='slab': it.append(('armor',.58,.62,.40,.34,cr,.4,None))
    elif ck=='fin': it.append(('hs',.70,.68,.22,.18,cr,'fin'))
    elif ck=='stair': it+= [('armor',.64,.62,.32,.14,cr,0,None),('armor',.74,.76,.22,.18,cr,0,None)]
    elif ck=='full': it.append(('armor',.40,.58,.58,.40,cr,.22,None))
    elif ck=='round': it.append(('hs',.72,.72,.14,.14,cr,'plate'))
    elif ck=='slash': it+= [('armor',.62,.60,.36,.36,cr,.5,None),('stripes',.62,.60,.36,.36,'hsalu',5,1,'any')]
    if accent:
        w,a=accent
        if w=='io': it.append(('neon',.03,.30,.10,.10,a))
        elif w=='edge': it.append(('neon',.95,.34,.03,.50,a))
        elif w=='chip': it.append(('neon',.62,.90,.32,.04,a))
        elif w=='slash': it.append(('neon',.70,.74,.18,.10,a))
        elif w=='top': it.append(('neon',.19,.10,.12,.04,a))
        elif w=='big': it.append(('neon',.08,.74,.56,.12,a))
    if batt and ck not in('full','slab','slash') and form!='itx': it.append(('batt',.80,.50,.06))
    it+=list(extra)
    return dict(ar=ar,mm=mm,pcb=pcb,items=it)
