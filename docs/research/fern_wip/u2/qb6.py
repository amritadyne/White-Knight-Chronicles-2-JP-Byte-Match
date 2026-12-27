from alt import *
import bat
s=open(S+'/gm/u2_00b33d60.cpp').read(); i=s.index('\nvoid f('); h=s[:i]
body=re.search(r'\{ (b->m_16 = 0;.*) \}\n//',s)[1].replace('b->','')
h=h.replace('u8 m_16; u32 m_20; };','u8 m_16; u32 m_20; Bq(u32 mem, u32 sz, u32 n, u32 tot); Bq(u32 sz, u32 n); ~Bq() { if (m_16) fn_00b2e380(m_4, m_20); } };').replace('u32 m_100; };','u32 m_100; Fq(u32 mem, u32 sz, u32 n, u32 tot); Fq(u32 sz, u32 n); };')
j=h.index('extern "C" {'); k=h.index('\n',j); ex=h[j:k]; h=h[:j]+h[k+1:]; h=h.replace('struct Es','struct Mu; struct Cv;\n'+ex+'\nstruct Es',1)
def go(a,V):
  r,D=bat.score(a,V,fl=['-O2']); k=r.index(min(r)); print(a,r); bat.show(a,D[k],700); open(S+('/gm/u2_%s.cpp' if r[k]==0 else '/keep/hw_%s.cpp')%a,'w').write(V[k])
AL=re.search(r'static inline u32 al.*\n#define.*\n',h)[0]; h=h.replace(AL,'').replace('struct Mu; struct Cv;',AL+'struct Mu; struct Cv;',1)
B0='inline Bq::Bq(u32 mem, u32 sz, u32 n, u32 tot) { %s }\n'%body
b1=body.replace('m_16 = 0','m_16 = 1')
IA='inline void in(u32 mem, u32 sz, u32 n, u32 tot, bool o);'
hh=h.replace('Bq(u32 sz, u32 n);','Bq(u32 sz, u32 n); void in(u32 mem, u32 sz, u32 n, u32 tot, bool o) { %s }'%body.replace('m_16 = 0','m_16 = o'))
V=[];W=[];X=[]
for own in ('stub_00b32aec(this, n);','stub_00b32aec(this, m_0);'):
  V.append(h+'\n'+B0+'Fq::Fq(u32 mem, u32 sz, u32 n, u32 tot) : Bq(mem, sz, n, tot) { %s }\n// as ._ZN2FqC1Ejjjj 00b34024\n'%own)
  V.append(hh+'\ninline Bq::Bq(u32 mem, u32 sz, u32 n, u32 tot) { in(mem, sz, n, tot, 0); }\nFq::Fq(u32 mem, u32 sz, u32 n, u32 tot) : Bq(mem, sz, n, tot) { %s }\n// as ._ZN2FqC1Ejjjj 00b34024\n'%own)
Z=['m_20 = n * al(sz, 128) + al(n * 12, 128); in(fn_00b2e4dc(al(m_20, 128), 128), sz, n, m_20, 1);','m_20 = n * al(sz, 128) + al(n * 12, 128); u32 m = fn_00b2e4dc(al(m_20, 128), 128); in(m, sz, n, m_20, 1);','u32 t = m_20 = n * al(sz, 128) + al(n * 12, 128); in(fn_00b2e4dc(al(t, 128), 128), sz, n, m_20, 1);','m_20 = n * al(sz, 128) + al(n * 12, 128); u32 mem = fn_00b2e4dc(al(m_20, 128), 128); u32 tot = m_20; '+b1,
 'm_20 = n * al(sz, 128) + al(n * 12, 128); u32 mem = fn_00b2e4dc(al(m_20, 128), 128); '+b1.replace('+ tot','+ m_20')]
for z in Z:
  X.append(hh+'\nBq::Bq(u32 sz, u32 n) { %s }\n// as ._ZN2BqC1Ejj 00b33dfc\n'%z)
  W.append(hh+'\ninline Bq::Bq(u32 sz, u32 n) { %s }\nFq::Fq(u32 sz, u32 n) : Bq(sz, n) { stub_00b32aec(this, n); }\n// as ._ZN2FqC1Ejj 00b33f08\n'%z)
go('00b34024',V); go('00b33dfc',X); go('00b33f08',W)
