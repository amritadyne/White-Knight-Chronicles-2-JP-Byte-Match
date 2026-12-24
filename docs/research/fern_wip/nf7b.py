import sys,os,itertools,random
import ne8; from ne8 import *
import sweep; from concurrent.futures import ThreadPoolExecutor
b0=body(F['00b82aa4'][0][1]); b0=b0[:b0.index('static inline void stx')].replace('#include "wkc2.h"\n','#include "wkc2.h"\n')
random.seed(5)
def pick(d): return {k:random.randrange(len(v)) for k,v in O_.items()}
fl=['loc','cube','dim','fmt','mip','d','pitch','w','h','off','remap']
O_={'i':['u8 i','u32 i','const u8 i'],
'rd':['none','all','fm','some'],
'fmo':[list(p) for p in itertools.permutations(range(3))],
'fmx':['({0} | {1} | {2}) | ({3} | {4} | {5})','({3} | {4} | {5}) | ({0} | {1} | {2})','{0} | {3} | {4} | {1} | {2} | {5}','{0} | {1} | {2} | {3} | {4} | {5}','({0} | {3} | {4}) | {1} | ({2} | {5})','{0} | {1} | ({2} | ({3} | {4} | {5}))','({3} | {4} | {5}) | {1} | {0} | {2}'],
're':['(W << 16) | H','H | (W << 16)'],'dp':['(D << 20) | P','P | (D << 20)'],
'lo':[list(p) for p in itertools.permutations(range(4))],
'inl':[0,1,2,3],
'pt':[0,1,2,3,4],
'ty':['Tx* t','const Tx* t','const Tx& t'],
'idx':['i * 32','(u32)i * 32','(i << 5)']}
def mk(c):
  g=lambda k:O_[k][c[k]]
  R={k:'t->'+k for k in fl}; pre=''
  if g('rd')=='all': pre=' '.join('u32 v_%s = t->%s;'%(k,k) for k in fl); R={k:'v_'+k for k in fl}
  if g('rd')=='fm':
    for k in fl[:5]: pre+=' u32 v_%s = t->%s;'%(k,k); R[k]='v_'+k
  if g('rd')=='some':
    for k in ('off','remap'): pre+=' u32 v_%s = t->%s;'%(k,k); R[k]='v_'+k
  A=['(%s + 1)'%R['loc'],'8','(%s << 8)'%R['fmt']]; A=[A[j] for j in g('fmo')]
  B=['(%s << 2)'%R['cube'],'(%s << 4)'%R['dim'],'(%s << 16)'%R['mip']]
  fm=g('fmx').format(*(A+B)); re_=g('re').replace('W',R['w']).replace('H',R['h']); dp=g('dp').replace('D',R['d']).replace('P',R['pitch'])
  L=[('fm',fm),('re',re_),('dp',dp),('of',R['off'])]
  ls=' '.join('u32 %s = %s;'%L[j] for j in g('lo')); rm=R['remap']; V={k:k for k,_ in L}
  if g('inl')==1: ls+=' u32 rm = %s;'%rm; rm='rm'
  if g('inl')==2: ls=' '.join('u32 %s = %s;'%L[j] for j in g('lo') if L[j][0]!='of'); V['of']=R['off']
  if g('inl')==3: ls=''; V=dict(L)
  pt=['u32* p = c->cur; u32* q = p; q[0] = A; q[1] = {of}; q[2] = {fm}; q = p + 3; q[0] = B; q[1] = {re}; q = p + 5; q[0] = C; q[1] = {dp}; q = p + 7; q[0] = D; q[1] = {rm}; c->cur = p + 9;','w3(c, A, {of}, {fm}); w2(c, B, {re}); w2(c, C, {dp}); w2(c, D, {rm});','u32* p = c->cur; p = v3(p, A, {of}, {fm}); p = v2(p, B, {re}); p = v2(p, C, {dp}); p = v2(p, D, {rm}); c->cur = p;','u32* p = c->cur; p[0] = A; p[1] = {of}; p[2] = {fm}; p += 3; p[0] = B; p[1] = {re}; p += 2; p[0] = C; p[1] = {dp}; p += 2; p[0] = D; p[1] = {rm}; p += 2; c->cur = p;','u32* q = c->cur; q[0] = A; q[1] = {of}; q[2] = {fm}; c->cur += 3; q = c->cur; q[0] = B; q[1] = {re}; c->cur += 2; q = c->cur; q[0] = C; q[1] = {dp}; c->cur += 2; q = c->cur; q[0] = D; q[1] = {rm}; c->cur += 2;'][c['pt']]
  ix=g('idx'); m=lambda n,o,i:'(%d << 18) | (0x%x + %s)'%(n,o,i)
  pt=re.sub(r'\bA\b',m(2,0x1a00,ix),pt); pt=re.sub(r'\bB\b',m(1,0x1a18,ix),pt); pt=re.sub(r'\bC\b',m(1,0x1840,'i * 4'),pt); pt=re.sub(r'\bD\b',m(1,0x1a10,ix),pt)
  pt=pt.format(of=V['of'],fm=V['fm'],re=V['re'],dp=V['dp'],rm=rm)
  ty=g('ty'); s='static inline void stx(Ct* c, %s, %s) { if (c->cur + 9 > c->end) { if (c->cb(c, 9) != 0) return; } %s %s %s }\nvoid f() { Tx* t = g.a->t; if (t) stx(g.b->c, g.i, %s); }'%(g('i'),ty,pre,ls,pt,'*t' if '&' in ty else 't')
  if '&' in ty: a,b=s.split('\nvoid f()'); s=a.replace('t->','t.')+'\nvoid f()'+b
  return '#include "wkc2.h"\n'+b0.replace('#include "wkc2.h"\n','')+s+'\n// as ._Z1fv 00b82aa4\n'
import re
sweep.flags(['-O3']); seen={}
def ev(cs):
  cs=[c for c in cs if tuple(c.values()) not in seen]
  with ThreadPoolExecutor(4) as p: r=list(p.map(sweep.one,[('00b82aa4',600+i%200,'x',mk(c)) for i,c in enumerate(cs)]))
  for c,q in zip(cs,r): seen[tuple(c.values())]=q[0]
  return [(q[0],c) for q,c in zip(r,cs)]
base=None
R=[]
for pt in (0,2,3):
  for rd in range(4):
    for inl in range(4):
      for lo in range(24):
        for fmx in (0,1):
          for ty in (0,2):
            R.append({'i':0,'rd':rd,'fmo':0,'fmx':fmx,'re':0,'dp':0,'lo':lo,'inl':inl,'pt':pt,'ty':ty,'idx':0})
random.shuffle(R)
pool=ev(R[:900]); pool.sort(key=lambda x:x[0]); print([(p[0],[p[1][k] for k in ('rd','fmx','lo','inl','pt','ty')]) for p in pool[:8]])
for rd in range(8):
  nx=[]
  for sc,c in pool[:6]:
    for _ in range(14):
      d=dict(c)
      for k in random.sample([k for k in O_ if k!='fmx'],random.choice((1,1,2,3))): d[k]=random.randrange(len(O_[k]))
      nx.append(d)
  u={tuple(d.values()):d for d in nx}
  pool+=ev(list(u.values())); pool.sort(key=lambda x:x[0])
  if pool[0][0]==0: break
print(pool[0])
open(os.environ['S']+'/best82aa4.cpp','w').write(mk(pool[0][1]))
p='build/try/sw/00b82aa4_599.cpp'; open(p,'w').write(mk(pool[0][1]))
if pool[0][0]==0: sweep.keep(p,'00b82aa4')
sweep.show('00b82aa4',p,60)
