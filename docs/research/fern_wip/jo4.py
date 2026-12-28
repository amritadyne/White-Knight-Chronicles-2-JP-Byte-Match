from hv1 import *; from cds import *; import gmk
s=open(S+'/hp/jo3_1.cpp').read(); init('00e7281c',s)
i=s.index('int CK::f(u8 id, float w) {'); e=s.index('// as'); print(s[i:e])
b=re.search(r'float r\[4\]; \} t; (t\.r.*?) m_s->m_16\.pb\(Hv\(t\.v\)\);',s[i:e]).group(1)
O=['o(21); o((u8)id);','m_s->m_28.pb(21); m_s->m_28.pb(id);','o(21); { const int k = id; m_s->m_28.pb(k); }','o(21); m_s->m_28.pb((int)id);','{ Sc* const s = m_s; s->m_28.pb(21); } o(id);','m_s->oi(21); m_s->oi(id);']
ST=['m_s->m_4 += 64; m_s->m_8 += 1; m_s->m_12 += 2;','{ Sc* const s = m_s; s->m_4 += 64; s->m_8 += 1; s->m_12 += 2; }','{ Sc* const s = m_s; s->m_8 += 1; s->m_4 += 64; s->m_12 += 2; }','{ Sc* const s = m_s; s->m_8++; s->m_12 += 2; s->m_4 += 64; }']
import itertools
z=['t.r[3] = 0.0f;','t.r[2] = 0.0f;','t.r[1] = 0.0f;','const int ix = m_s->m_16.n;']
B=[]
for p in set(itertools.permutations(z+['t.r[3] = 0.0f;'])): B.append('t.r[0] = w; '+' '.join(p))
for p in set(itertools.permutations(z)): B+=['t.r[0] = w; t.r[3] = 0.0f; '+' '.join(p),'t.r[0] = w; '+' '.join(p)+' t.r[3] = 0.0f;']
B=list(dict.fromkeys(B))
r=cds('00e7281c',s,[('b',b,B),('sig','int f(u8 id, float w)',[]),('o','o(21); o(id);',O),('st','st(64, 1, 2);',ST),('pbv','m_s->m_16.pb(Hv(t.v));',['m_s->m_16.pb(t.v);','v(Hv(t.v));','{ const Hv z(t.v); m_s->m_16.pb(z); }','m_s->av(Hv(t.v));'])],secs=100,out='hp/jo4'); raw(r,n=0,m=40)
