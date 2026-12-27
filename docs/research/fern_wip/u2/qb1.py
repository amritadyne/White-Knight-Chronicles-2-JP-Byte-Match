exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
h=open(S+'/u2/qa.h').read()+'static inline u32 al(u32 v, u32 a) { return (v + a - 1) & ~(a - 1); }\n#define TR(c) if (!(c)) __asm__ volatile ("tw 31,1,1");\n'+stub('void','stub_00b32aec','Fq*, u32')
B1='static inline void in(Bq* b, u32 mem, u32 sz, u32 n, u32 tot) { %s }\n'
SL=['u32 d = mem + al(n * 12, 128); for (u32 i = 0; i < n; i++) { Es* e = &b->m_8[i]; e->m_0 = d; e->m_8 = 0; e->m_4 = 0; d += b->m_12; }','Es* s = (Es*)mem; u32 d = mem + al(n * 12, 128); for (u32 i = 0; i < n; i++) { s[i].m_0 = d; s[i].m_4 = 0; s[i].m_8 = 0; d += sz; }','u32 d = mem + al(n * 12, 128); for (u32 i = 0; i < n; i++) { Es* e = &((Es*)mem)[i]; e->m_0 = d; e->m_4 = 0; e->m_8 = 0; d += sz; }']
HD=['b->m_0 = n; b->m_4 = mem; b->m_8 = (Es*)mem; b->m_12 = sz; b->m_16 = %d;','b->m_16 = %d; b->m_0 = n; b->m_12 = sz; b->m_4 = mem; b->m_8 = (Es*)mem;']
TL=['TR(d <= mem + tot)','TR(mem + tot >= d)']
O=[];P=[];Q=[]
for hd in HD:
 for sl in SL:
  for tl in TL:
   bd=' '.join((hd%0,sl,tl)); b1=' '.join((hd%1,sl,tl))
   I=B1%b1
   O.append((h,bd)); P.append((h,bd.replace('b->','q->').replace('(Bq*)','')+' stub_00b32aec(q, n);'))
   Q.append((h+I,'b->m_20 = al(sz, 128) * n + al(n * 12, 128); u32 m = fn_00b2e4dc(al(b->m_20, 128), 128); in(b, m, sz, n, b->m_20);'))
   Q.append((h+I,'b->m_20 = n * al(sz, 128) + al(n * 12, 128); u32 m = fn_00b2e4dc(al(b->m_20, 128), 128); in(b, m, sz, n, b->m_20);'))
A('00b33d60','Bq* b, u32 mem, u32 sz, u32 n, u32 tot','P2Bqjjjj',O,'void',600)
A('00b34024','Fq* q, u32 mem, u32 sz, u32 n, u32 tot','P2Fqjjjj',P,'void',600)
A('00b33dfc','Bq* b, u32 sz, u32 n','P2Bqjj',Q,'void',800)
A('00b33f08','Fq* b, u32 sz, u32 n','P2Fqjj',[(a,c+' stub_00b32aec(b, n);') for a,c in Q],'void',800)
