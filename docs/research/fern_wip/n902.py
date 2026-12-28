import os,sys,re,itertools,random; S=os.environ['S']; sys.path.insert(0,S); from n901 import *
from dual_c import comp; from concurrent.futures import ThreadPoolExecutor; import bat
ZW=rp(('(u32)io.width() <= n ?','({ const u32& a_ = (u32)io.width(); a_ <= n; }) ?'))
C={ # name: list of alternatives
'ctor':['Li l("C"); in(l);','in(Li("C"));'],
'g':[rp(),rp(('  u32 fd = p->fd();\n  const Bs<char> g = p->gr();\n','  u32 fd = p->fd();\n  Bs<char> g = p->gr();\n')),],
'sel':[rp(),rp(('  const Mb_A* p = 0;\n','  const Mb_A* p;\n')),rp(('  if (i) p = &uf1_A(io.getloc()); else p = &uf0_A(io.getloc());','  if (i) { const Mb_A& r_ = uf1_A(io.getloc()); p = &r_; } else { const Mb_A& r_ = uf0_A(io.getloc()); p = &r_; }')),rp(('  const Mb_A* p = 0;\n  if (i) p = &uf1_A(io.getloc()); else p = &uf0_A(io.getloc());','  const Mb_A* p = i ? &uf1_A(io.getloc()) : &uf0_A(io.getloc());'))],
'dc':[rp(),rp(('  Pt pt; Bs<E> sg;','  Bs<E> sg; Pt pt;')),],
'sy':[rp(),rp(('  Bs<E> sy;\n','')),][:1],
'uf':[rp(),rp(('  Lk l(0); const Fb* ps = ps_A; u32 i = id_A;','  Lk l(0); const Fb* ps = ps_A; const u32 i = id_A;')),rp(('return *(const Mb_A*)pf;\n}\nstruct Mw','return *(const Fc_A*)pf;\n}\nstruct Mw')),],
'pf':[rp(),rp(('Pt pf() const { return dpf(); } Pt nf() const { return dnf(); }','Pt pf() const { return dpf(); } Pt nf() const { return dnf(); }')),rp(('p->nf()','p->dnf()'),('p->pf()','p->dpf()')),],
'st':[rp(),rp(('p->ns()','p->dns()'),('p->ps()','p->dps()')),rp(('p->gr()','p->dgr()')),rp(('p->cs()','p->dcs()'))],
}
def mk(c,opt=OPN,extra=rp()):
  k=list(C); d=dict(PQ['Ir']); f0=d.pop('f')
  return gen(opt=opt,ctor=C['ctor'][c[0]],f=ap(f0,CA,ZW,*[C[k[i]][c[i]] for i in range(1,len(k))],extra),**d)
def sl(t):
  o=[]
  for x in t:
    m=re.match(r'addi r\d+,r1,(\d+)$',x.split('|')[0].split('>')[-1].strip()) or re.search(r'addi r\d+,r1,(\d+)',x)
    if m: o.append(int(m.group(1)))
  return o
if __name__=='__main__':
  ks=list(itertools.product(*[range(len(v)) for v in C.values()])); random.seed(2); random.shuffle(ks); ks=[(0,)*len(C)]+ks[:300]
  J=[(mk(c),''.join(map(str,c))) for c in ks]
  T=sl(bat.target(NA)); 
  def one(j):
    try: return sl(comp(YR,j[0],['-O2']))
    except Exception as e: return []
  with ThreadPoolExecutor(4) as p: R=list(p.map(one,J))
  r=[]
  D={}
  for j,s in zip(J,R):
    n=sum(a==b for a,b in zip(T,s)) if len(s) else -1; D.setdefault((n,len(s),tuple(s[:9])),[]).append(j[1])
  print(len(T),T[:12]); 
  for k in sorted(D,reverse=True)[:14]: print(k,len(D[k]),D[k][:5])
