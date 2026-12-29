import subprocess,os,sys,itertools
from multiprocessing.dummy import Pool
S=os.environ['S']
A='.lc(*c.a, *c.b, t, f, (&c)->r2 != 0 ? &g : 0);'
W='const int n = j->n;'; LP='char* cu = (char*)cb;'
V={}
for b in ('pp','pq'):
  s0=open('build/try/%s.cpp'%b).read(); assert A in s0
  for tn,(td,ta) in {'t':('','t'),'cast':('','*(Ic*)(u32)&t'),'castpre':('Ic* const tp = (Ic*)(u32)&t;','*tp'),'vol':('Ic& tr = t;','tr')}.items():
   for fn,(fd,fa) in {'f':('','f'),'cast':('','*(Fb*)(u32)&f'),'castpre':('Fb* const fp = (Fb*)(u32)&f;','*fp'),'castb':('','*(Bc*)(u32)(Bc*)&f')}.items():
    for gn,ga in {'g':'(&c)->r2 != 0 ? &g : 0','gc':'c.r2 ? (Bc*)(u32)&g : 0'}.items():
     V[b,tn,fn,gn]=s0.replace(A,'.lc(*c.a, *c.b, %s, %s, %s);'%(ta,fa,ga)).replace(LP,td+fd+LP)
def r(k):
  i=list(V).index(k); f='build/try/a3_%d.cpp'%i; open(f,'w').write(V[k]); t=S+'/t2_%d'%i
  subprocess.run('python3 $S/sbx.py 00fe06b8 _Z2jbPvP2Jb %s > %s 2>&1'%(f,t),shell=True)
  o=subprocess.run("sed 's#/t2#/t2_%d#' $S/sbo.py > $S/sbo_%d.py; python3 $S/sbo_%d.py q"%(i,i,i),shell=True,capture_output=True,text=True).stdout.strip(); os.remove(f); return o,k
for x in sorted(Pool(4).map(r,V),key=lambda x:int(x[0].split()[-1]))[:12]: print(x)
