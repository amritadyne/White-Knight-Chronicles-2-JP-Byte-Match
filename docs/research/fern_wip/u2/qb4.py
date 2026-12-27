from alt import *
import bat
s=open(S+'/gm/u2_00b33d60.cpp').read(); i=s.index('\nvoid f('); h=s[:i]
body=re.search(r'\{ (b->m_16 = 0;.*) \}\n//',s)[1]
b1=body.replace('b->m_16 = 0','b->m_16 = 1')
def go(a,V,nm):
  r,D=bat.score(a,V,fl=['-O2']); k=r.index(min(r)); print(a,r); bat.show(a,D[k],700); open(S+('/gm/u2_%s.cpp' if r[k]==0 else '/keep/hj_%s.cpp')%a,'w').write(V[k])
IN='static inline %s in(Bq* b, u32 mem, u32 sz, u32 n, u32 tot) { %s }\n'
V=[]
SG='void f(Fq* q, u32 mem, u32 sz, u32 n, u32 tot) { %s }\n// as ._Z1fP2Fqjjjj 00b34024\n'
V.append(h+'\n'+SG%(body.replace('b->','q->')+' stub_00b32aec(q, n);'))
V.append(h+'\n'+IN%('void',body)+SG%'in(q, mem, sz, n, tot); stub_00b32aec(q, n);')
V.append(h+'\n'+IN%('void',body.replace('n * 12','(n + 0) * 12').replace('i < n','i < n'))+SG%'Bq* b = q; in(b, mem, sz, n, tot); stub_00b32aec(q, n);')
V.append(h+'\n'+IN%('void',body)+'static inline void i2(Fq* q, u32 mem, u32 sz, u32 n, u32 tot) { in(q, mem, sz, n, tot); stub_00b32aec(q, n); }\n'+SG%'i2(q, mem, sz, n, tot);')
bb=body.replace('d += sz; }','d += sz; }')
V.append(h+'\n'+SG%('Bq* b = q; u32 c = n; '+body.replace('b->m_0 = n','b->m_0 = c').replace('i < n','i < c')+' stub_00b32aec(q, n);'))
V.append(h+'\n'+SG%('u32 c = n; '+body.replace('b->','q->')+' stub_00b32aec(q, c);'))
go('00b34024',V,'')
V=[];W=[]
B1=[b1,b1.replace('TR((u32)d <= (u32)mem + tot)','TR((u32)d <= (u32)mem + b->m_20)'),b1.replace('b->m_12 = sz; b->m_4 = (u32)mem;','b->m_4 = (u32)mem; b->m_12 = sz;')]
for bb in B1:
 for q in ('b->m_20 = n * al(sz, 128) + al(n * 12, 128); in(b, fn_00b2e4dc(al(b->m_20, 128), 128), sz, n, b->m_20);','b->m_20 = n * al(sz, 128) + al(n * 12, 128); u32 m = fn_00b2e4dc(al(b->m_20, 128), 128); in(b, m, sz, n, b->m_20);','u32 g = al(sz, 128); b->m_20 = n * g + al(n * 12, 128); u32 m = fn_00b2e4dc(al(b->m_20, 128), 128); in(b, m, sz, n, b->m_20);','b->m_20 = n * al(sz, 128) + al(n * 12, 128); u32 mem = fn_00b2e4dc(al(b->m_20, 128), 128); u32 tot = b->m_20; '+bb,'b->m_20 = n * al(sz, 128) + al(n * 12, 128); u32 mem = fn_00b2e4dc(al(b->m_20, 128), 128); '+bb.replace('+ tot','+ b->m_20')):
  V.append(h+'\n'+IN%('void',bb)+'void f(Bq* b, u32 sz, u32 n) { %s }\n// as ._Z1fP2Bqjj 00b33dfc\n'%q)
  W.append(h+'\n'+IN%('void',bb)+'void f(Fq* b, u32 sz, u32 n) { %s stub_00b32aec(b, n); }\n// as ._Z1fP2Fqjj 00b33f08\n'%q)
  W.append(h+'\n'+IN%('void',bb)+'static inline void i2(Bq* b, u32 sz, u32 n) { %s }\nvoid f(Fq* b, u32 sz, u32 n) { i2(b, sz, n); stub_00b32aec(b, n); }\n// as ._Z1fP2Fqjj 00b33f08\n'%q)
go('00b33dfc',V,''); go('00b33f08',W,'')
