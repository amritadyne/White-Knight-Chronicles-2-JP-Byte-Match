# every kept near-miss with other flag sets
import os,re,glob,sys
from swd import *
import bat
from multiprocessing.pool import ThreadPool
S=os.environ['S']; pat=re.compile(sys.argv[1]) if len(sys.argv)>1 else re.compile('.')
FL=[['-O2'],['-O2','-fno-strict-aliasing'],['-O3'],['-O3','-fno-strict-aliasing'],['-O2','-fno-exceptions'],['-O2','-fno-strict-aliasing','-fno-exceptions'],['-O3','-fno-strict-aliasing','-fno-exceptions'],['-O3','-fno-exceptions']]
J=[]
for f in sorted(glob.glob(S+'/keep/*.cpp')+glob.glob(S+'/best/*.cpp')+glob.glob(S+'/fam_*.cpp')):
    m=re.findall(r'(?<![0-9a-f])(00[0-9a-f]{6})(?![0-9a-f])',os.path.basename(f))
    if not m or not pat.search(m[-1]): continue
    s=open(f).read(); a=m[-1]
    if 'fn_'+a not in s: continue
    for i,fl in enumerate(FL): J.append((f,a,i,s))
def g(t):
    n,(f,a,i,s)=t
    try:
        r=compf('fn_'+a,n,s,FL[i])
        return f,a,i,(bat.sc(bat.target(a),r[1]) if r!='x' and r else 9999)
    except Exception as e: return f,a,i,9998
R={}
for f,a,i,sc in ThreadPool(4).map(g,list(enumerate(J))): R.setdefault((a,f),{})[i]=sc
for (a,f),d in sorted(R.items()):
    m=min(d.values())
    if m<9000 and (m==0 or m<min(d[0],d[2],d[6])): print(a,os.path.basename(f),d)
print(len(R))
