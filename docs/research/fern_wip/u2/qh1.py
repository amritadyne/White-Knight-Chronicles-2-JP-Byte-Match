import bat,os,itertools,re
S=os.environ['S']
def go(a,V,f):
  V=list(dict.fromkeys(V)); r,D=bat.score(a,V,fl=['-O2']); k=r.index(min(r)); print(a,sorted(r)[:8]); bat.show(a,D[k],400); open(S+('/gm/%s'%f if r[k]==0 else '/keep/hj_%s.cpp'%a),'w').write(V[k])
s=open(S+'/gm/u2_00b33d60.cpp').read(); V=[]
b0='u32 d = (u32)((char*)mem + al(n * 12, 128)); for (u32 i = 0; i < n; i++) { s[i].m_0 = (u32)d; s[i].m_4 = 0; s[i].m_8 = 0; d += sz; }'; assert b0 in s
for d0 in ('u32 d = (u32)((char*)mem + al(n * 12, 128));','u32 d = al(n * 12, 128) + mem;','u32 d = mem + al(n * 12, 128);','char* d = (char*)mem + al(n * 12, 128);','char* d = (char*)(mem + al(n * 12, 128));'):
 for st in ('d += sz;','d = sz + d;','d = d + sz;','d = &d[sz];'):
  for lp in ('for (u32 i = 0; i < n; i++)','for (u32 i = 0; i != n; i++)','for (int i = 0; i != n; i++)','for (int i = 0; i < (int)n; i++)','for (u32 i = 0; i < b->m_0; i++)'):
    if 'd[' in st and 'char* d' not in d0: continue
    if 'sz + d' in st and 'char* d' in d0: pass
    V.append(s.replace(b0,'%s %s { s[i].m_0 = (u32)d; s[i].m_4 = 0; s[i].m_8 = 0; %s }'%(d0,lp,st)))
for tr in ('(u32)mem + tot','tot + (u32)mem'):
  V.append(s.replace('(u32)mem + tot',tr))
go('00b33d60',V,'u2_00b33d60.cpp')
s=open(S+'/gm/u2_00b34024.cpp').read(); i=s.index('struct Bq'); print(s[i:i+1800])
s=open(S+'/rtok/00ac076c.cpp').read(); V=[]
for t in ('Da* zz0_ = p;','char* zz = (char*)p;'):
 for x in ('zz0_->m_396[i].m_0','(zz0_->m_396 + i)->m_0','((Sl*)((char*)zz0_ + 396) + i)->m_0','((Sl*)((char*)zz0_ + i * 32 + 396))->m_0','((Sl*)(i * 32 + (char*)zz0_ + 396))->m_0','((Sl*)(i * 32 + (u32)zz0_ + 396))->m_0','(i + zz0_->m_396)->m_0'):
  if 'char* zz ' in t: t2=t; x2=x.replace('zz0_->','((Da*)zz)->').replace('(char*)zz0_','zz').replace('(u32)zz0_','(u32)zz')
  else: t2=t;x2=x
  V.append(s.replace('Da* zz0_ = p;',t2).replace('zz0_->m_396[i].m_0',x2))
  V.append(s.replace('Da* zz0_ = p;','').replace('zz0_->m_396[i].m_0',x.replace('zz0_','p')))
go('00ac076c',V,'u2_00ac076c.cpp')
