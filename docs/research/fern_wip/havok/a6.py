import subprocess,os,shutil,itertools,sys
from multiprocessing.dummy import Pool
S=os.environ['S']; s0=open('build/try/pq.cpp').read()
D='Fb f(bf, 16); Fb g(bg, 16);'; assert D in s0
O='inline void* operator new(__SIZE_TYPE__, void* p) { return p; }'
V={}
AL=' __attribute__((aligned(16)))'
for on,o in {'n':O,'zz':O.replace('void* p) {','void* p) throw() {')}.items():
 for dn,d in {'loc':D,'st':'char sa_[sizeof(Fb)]%s; char sb_[sizeof(Fb)]%s; Fb& f = *new (sa_) Fb(bf, 16); Fb& g = *new (sb_) Fb(bg, 16);'%(AL,AL),
  'stp':'char sa_[sizeof(Fb)]%s; char sb_[sizeof(Fb)]%s; Fb* const fp = new (sa_) Fb(bf, 16); Fb* const gp = new (sb_) Fb(bg, 16);'%(AL,AL),
  'stc':'char sa_[sizeof(Fb)]%s; char sb_[sizeof(Fb)]%s; Fb& f = (Fb&)sa_; Fb& g = (Fb&)sb_; new (&f) Fb(bf, 16); new (&g) Fb(bg, 16);'%(AL,AL)}.items():
  for cn,c in {'q':'','un':1}.items():
   s=s0.replace(O,o).replace(D,d)
   if dn=='stp': s=s.replace('t, f,','t, *fp,').replace('(&f)','(fp)').replace('(&g)','(gp)').replace('&g : 0);','gp : 0);').replace('f.n.p;','fp->n.p;').replace('g.n.p;','gp->n.p;')
   if c: s=s.replace('(&c)->r2 != 0 ? &g : 0','c.r2 ? (Bc*)&g : (Bc*)0')
   for an in ('','asm'):
    V[on,dn,cn,an]=s.replace('const Dp* const d = ci->d.p;','const Dp* const d = ci->d.p; __asm__ volatile ("");') if an else s
def r(k):
  i=list(V).index(k); f='build/try/a6_%d.cpp'%i; open(f,'w').write(V[k]); d=S+'/zz_%d'%i; os.makedirs(d)
  o=subprocess.run('python3 $S/sbx.py 00fe06b8 _Z2jbPvP2Jb %s > %s/t2 2>&1; sed "s#os.environ\\[.S.\\]#\'%s\'#" $S/sbo.py > %s/o.py; python3 %s/o.py q'%(f,d,d,d,d),shell=True,capture_output=True,text=True); os.remove(f);  return k,(open(d+'/t2').read()[:0] if 0 else '')+(o.stdout+o.stderr[-80:]).strip()
V={k:v for k,v in V.items() if k[0]=='n' and k[1]=='stp'}
if __name__=='__main__':
  os.system('rm -rf $S/zz_*')
  for x in Pool(4).map(r,V): print(x)
