"""v2: smallest chip enlargement (about each chip's centre, clamped to the board) that gets a bare board to 3+ macro regions."""
import sys,subprocess,re,copy,json
import bare_specs,build_v2
import os
QA=os.path.join(os.path.dirname(os.path.abspath(__file__)),'qa','icon_qa.py')
def qa(k):
    o=subprocess.run(['python3',QA,os.path.join(build_v2.ICONDIR,f'{k}_v5sotn.png')],capture_output=True,text=True).stdout
    return int(re.search(r"macro_regions_64px': (\d+)",o).group(1)), o.split()[0], ('top-left' in o)
def scaled(items,f,types,only=None):
    out=[]
    for i,it in enumerate(items):
        if it[0] in types and (only is None or i in only):
            t,u0,v0,u1,v1=it[:5]; cu,cv=(u0+u1)/2,(v0+v1)/2; hw,hh=(u1-u0)/2*f,(v1-v0)/2*f
            it=(t,round(cu-hw,2),round(cv-hh,2),round(cu+hw,2),round(cv+hh,2))+tuple(it[5:])
        out.append(it)
    return out
if __name__=='__main__':
    res={}
    for k in sys.argv[1:]:
        base=copy.deepcopy(bare_specs.B[k]['items'])
        for types in (('chip',),('chip','rows','hs')):
            done=False
            for f in [1.0+.05*i for i in range(0,11)]:
                bare_specs.B[k]['items']=scaled(base,f,types)
                build_v2.build(k); n,v,_=qa(k)
                if n>=3 and v=='PASS': res[k]=(types,round(f,2)); done=True; break
            if done: break
        else:
            bare_specs.B[k]['items']=base; res[k]=None
        print(k,res[k],flush=True)
    json.dump(res,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'data','grow_result.json'),'w'))
