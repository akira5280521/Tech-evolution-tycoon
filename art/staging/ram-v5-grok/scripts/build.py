import os as _os
_os.chdir(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))  # staging root
import sys,json,specs,specs_b
ORDER=['m-2102','m-2107','m-4096','m-tms4030','m-4mcd','m-4027','m-16mcs','m-4116','m-4164','q-ext80','m-41256','m-simm256','m-cpq1','m-cpq2','m-cpq4','m-cpq8','m-a310-1','m-simm1','m-a310-4','m-simm4','m-simm72-4','m-a1200-chip','m-a1200-fast4','m-simm72','m-a1200-fast8','m-edo','q-coast256','q-coast512','m-pc66','m-pc100','m-pc133','m-rimm800','m-ddr266','m-ddr333']
import zlib
from specs_2b import ORDER2B
ORDER2A=list(ORDER)
ORDER=ORDER+ORDER2B
def main():
  out=sys.argv[1] if len(sys.argv)>1 else "icons_v5"
  _os.makedirs(out,exist_ok=True)
  D=specs.S(); D.update(specs_b.B())
  import specs_r2; D.update(specs_r2.D())
  import specs_2b; D.update(specs_2b.D())
  only=sys.argv[2:] or ORDER
  for k in only:
      ic=D[k](); ic.finish(zlib.crc32(k.encode())); 
      K=__import__('cpukit'); 
      n=ic.save(f'{out}/{k}_v5sotn.png'); print(k,n)

if __name__=='__main__': main()
