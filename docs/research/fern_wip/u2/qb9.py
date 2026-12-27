t=open(__import__('os').environ['S']+'/u2/qb6.py').read().split("V=[];W=[];X=[]")[0]
exec(t)
PR=[]
for mt in ('u32','char*'):
 for dt in ('u32','char*','int'):
  for lp in ('char* q = (char*)d; for (u32 i = 0; i < n; i++, q += sz) { s[i].m_0 = (u32)q; s[i].m_4 = 0; s[i].m_8 = 0; } d = (DD)q;','char* q = (char*)d; for (u32 i = 0; i < n; i++) { s[i].m_0 = (u32)(q + i * sz); s[i].m_4 = 0; s[i].m_8 = 0; } if (n) d = (DD)(q + n * sz);','for (u32 i = 0; i < n; i++) { s[i].m_0 = (u32)d; s[i].m_4 = 0; s[i].m_8 = 0; d = (DD)((char*)d + sz); }','for (u32 i = 0; i < n; i++) { s[i].m_0 = (u32)d; s[i].m_4 = 0; s[i].m_8 = 0; d = (DD)((u32)d + sz); }','for (u32 i = 0; i < n; i++) { s[i].m_0 = (u32)d; s[i].m_4 = 0; s[i].m_8 = 0; d = (DD)(sz + (u32)d); }','for (u32 i = 0; i < n; i++) { s[i].m_0 = (u32)d; s[i].m_4 = 0; s[i].m_8 = 0; d += sz; }','for (u32 i = 0; i < n; i++, d += sz) { Es* e = &m_8[i]; e->m_0 = (u32)d; e->m_4 = 0; e->m_8 = 0; }','for (u32 i = 0; i < n; i++) { Es* e = s + i; e->m_0 = (u32)d; e->m_4 = 0; e->m_8 = 0; d = d + sz; }','for (u32 i = 0; i < m_0; i++) { s[i].m_0 = (u32)d; s[i].m_4 = 0; s[i].m_8 = 0; d += m_12; }','for (u32 i = 0; i < n; i++) { s[i].m_0 = (u32)d; s[i].m_4 = 0; s[i].m_8 = 0; d += m_12; }','for (u32 i = 0; i < m_0; i++) { s[i].m_0 = (u32)d; s[i].m_4 = 0; s[i].m_8 = 0; d += sz; }'):
   for sg in ('u32 sz, u32 n','int sz, int n','u32 sz, int n'):
    PR.append((mt,dt,lp.replace('DD',dt),sg))
V=[];W=[];X=[];Y=[]
for mt,dt,lp,sg in PR:
  b='m_16 = o; m_12 = sz; m_4 = (u32)mem; m_8 = (Es*)mem; m_0 = n; Es* s = (Es*)mem; %s d = (%s)((char*)mem + al(n * 12, 128)); %s TR((u32)d <= (u32)mem + tot)'%(dt,dt,lp)
  hh=h.replace('Bq(u32 sz, u32 n);','Bq(u32 sz, u32 n); void in(%s mem, %s, u32 tot, bool o) { %s }'%(mt,sg,b))
  c='(%s)'%mt if mt!='u32' else ''
  Y.append(hh+'\nBq::Bq(u32 mem, u32 sz, u32 n, u32 tot) { in(%smem, sz, n, tot, 0); }\n// as ._ZN2BqC1Ejjjj 00b33d60\n'%c)
  V.append(hh+'\ninline Bq::Bq(u32 mem, u32 sz, u32 n, u32 tot) { in(%smem, sz, n, tot, 0); }\nFq::Fq(u32 mem, u32 sz, u32 n, u32 tot) : Bq(mem, sz, n, tot) { stub_00b32aec(this, n); }\n// as ._ZN2FqC1Ejjjj 00b34024\n'%c)
  z='m_20 = n * al(sz, 128) + al(n * 12, 128); in(%sfn_00b2e4dc(al(m_20, 128), 128), sz, n, m_20, 1);'%c
  X.append(hh+'\nBq::Bq(u32 sz, u32 n) { %s }\n// as ._ZN2BqC1Ejj 00b33dfc\n'%z)
  W.append(hh+'\ninline Bq::Bq(u32 sz, u32 n) { %s }\nFq::Fq(u32 sz, u32 n) : Bq(sz, n) { stub_00b32aec(this, n); }\n// as ._ZN2FqC1Ejj 00b33f08\n'%z)
def go2(a,V):
  B=[]
  for i in range(0,len(V),60):
    r,D=bat.score(a,V[i:i+60],fl=['-O2']); B+=[(x,i+j,D.get(j) if hasattr(D,'get') else D[j]) for j,x in enumerate(r)]
  B.sort(key=lambda b:b[:2]); print(a,[b[:2] for b in B[:6]],PR[B[0][1]]); bat.show(a,B[0][2],600); open(S+('/gm/u2_%s.cpp' if B[0][0]==0 else '/keep/hw_%s.cpp')%a,'w').write(V[B[0][1]])
go2('00b33d60',Y) if 0 else None
go2('00b34024',V); go2('00b33dfc',X); go2('00b33f08',W)
