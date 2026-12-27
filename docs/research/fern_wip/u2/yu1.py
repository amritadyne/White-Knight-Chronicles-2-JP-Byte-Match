from alt import *
import itertools
s=src('00ab1768'); m=re.search(r'p->m_612 = p->m_616 = (\w+); p->m_620 = p->m_624 = p->m_628 = 0;',s); V=[]
f1=['p->m_616 = K; p->m_612 = K; p->m_620 = 0; p->m_624 = 0; p->m_628 = 0;','p->m_612 = K; p->m_616 = K; p->m_620 = 0; p->m_624 = 0; p->m_628 = 0;','p->m_616 = p->m_612 = K; p->m_620 = p->m_624 = p->m_628 = 0;','p->m_616 = K; p->m_612 = K; p->m_628 = p->m_624 = p->m_620 = 0;','p->m_612 = p->m_616 = K; p->m_628 = p->m_624 = p->m_620 = 0;']
pt=re.compile(r'p->m_612 = p->m_616 = (\w+); p->m_620 = p->m_624 = p->m_628 = 0;')
for x in f1:
  V.append(pt.sub(lambda m:x.replace('K',m[1]),s))
  t=V[-1]
  V.append(re.sub(r'p->m_608 = d \+ p->m_560; (p->m_6.*?m_62\d = 0;) (?=p)',r'\1 p->m_608 = d + p->m_560; ',t))
run('00ab1768',V,500)
s=src('00ab2c48'); run('00ab2c48',[s.replace('p->m_676 = 0; p->m_672 = 0;',x) for x in ('p->m_672 = 0; p->m_676 = 0;','p->m_676 = p->m_672 = 0;','p->m_672 = p->m_676 = 0;')]+[s.replace('p->m_676 = 0; p->m_672 = 0;',x).replace('p->m_7 = 1;','p->m_7 = 1;').replace('p->m_8 = 1; '+x,x+' p->m_8 = 1;') for x in ('p->m_672 = 0; p->m_676 = 0;',)],500)
s=src('00ab1e44'); 
s=s.replace('char st[600]','char st[540]')
V=[s,re.sub(r'char p1\[512\]; char p0\[512\];','char b1[512]; char b0[512]; char* p0 = b0; char* p1 = b1;',s),re.sub(r'char p1\[512\]; char p0\[512\];','char b1[512]; char b0[512]; char* p0 = b0; char* p1 = b1;',s).replace('q.m_16 = p0','q.m_16 = b0').replace('q.m_20 = p1','q.m_20 = b1')]
V+=[re.sub(r'\n(int|s64) f\(',r'\nstatic inline void clr(char* p) { *p = 0; }\n\1 f(',s).replace('p0[0] = 0; p1[0] = 0;','clr(p0); clr(p1);')]
V+=[v.replace('u8 m_36, m_37;','bool m_36, m_37;') for v in V[2:3]]
run('00ab1e44',V,1200)
