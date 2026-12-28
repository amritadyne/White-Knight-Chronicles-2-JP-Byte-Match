# trc.py: block frequencies (bbro dump) of every variant of a driver's list J; groups by frequency set
import os,sys,re,subprocess,glob,shutil
from multiprocessing.pool import ThreadPool
S=os.environ['S']; CC=glob.glob('tools/ppu-gcc/bin/*g++')[0]; I=os.getcwd()+'/include'; CC=os.path.abspath(CC)
def fr(k,src,fl,mark):
  d=S+'/trc/%d'%k; os.makedirs(d,exist_ok=True); open(d+'/a.cpp','w').write(src)
  subprocess.run([CC,*fl,'-I'+I,'-fdump-rtl-bbro','-S','a.cpp','-o','a.s'],cwd=d,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
  f=glob.glob(d+'/a.cpp.*bbro'); 
  if not f: return None
  t=open(f[0]).read(); i=t.find(mark); t=t[i:]
  shutil.rmtree(d)
  return tuple(re.findall(r'^Trace \d+ \(round \d+\): +(.*)$',t[:t.find(';; Function',20) if t.find(';; Function',20)>0 else None],re.M))
def go(J,fl=['-O2'],mark='D1Ev)'):
  D={}
  for k,r in enumerate(ThreadPool(3).map(lambda k:fr(k,J[k][0],fl,mark),range(len(J)))):
    if r: D.setdefault(tuple(sorted(set(re.findall(r'\[(\d+)\]',' '.join(r))),key=int)),[]).append((J[k][1],r))
  for s in D: print(s,len(D[s]),D[s][0][0])
