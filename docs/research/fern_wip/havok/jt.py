# joint grid: jt.py BASE SPEC "sym addr" ... : counts differing words (reloc-masked) per function
import sys,os,re; S=os.environ['S']; sys.path[:0]=[S,'tools']
import check; from pathlib import Path
from multiprocessing import Pool
import subprocess
b,sp=sys.argv[1:3]; ns={}; exec(open(sp).read(),ns); t0=open(b).read()
FL='-O3 -fno-strict-aliasing -fno-exceptions'
def go(x):
  n,t=x; f='build/try/jt_%d.cpp'%os.getpid(); open(f,'w').write(t)
  r=subprocess.run(['python3','tools/try.py',f]+FL.split(),capture_output=True,text=True).stdout
  return n,re.findall(r'(?m)^([0-9a-f]{8}) +([\d.]+)%',r),t
if __name__=='__main__':
  L=list(ns['gen'](t0)); print(len(L)); best=-1; R=[]
  with Pool(4) as P:
    for n,r,t in P.imap_unordered(go,L,2):
      s=sum(float(p) for _,p in r); R.append((s,n,[p for _,p in r]))
      if s>best: best=s; open(S+'/jt_best.cpp','w').write(t)
      if r and all(p=='100.00' for _,p in r): print('EXACT',n,flush=True); break
    P.terminate()
  R.sort(key=lambda r:-r[0]); sn=set()
  for r in R:
    if r[0] in sn: continue
    sn.add(r[0]); print(r)
    if len(sn)>8: break
  os._exit(0)
