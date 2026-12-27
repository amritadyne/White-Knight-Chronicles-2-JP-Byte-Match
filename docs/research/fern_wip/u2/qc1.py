import itertools
t=open(__import__('os').environ['S']+'/u2/qb6.py').read().split("V=[];W=[];X=[]")[0]
exec(t)
def go2(a,V,PR):
  B=[]
  for i in range(0,len(V),60):
    r,D=bat.score(a,V[i:i+60],fl=['-O2']); B+=[(x,i+j,D.get(j) if hasattr(D,'get') else D[j]) for j,x in enumerate(r)]
  B.sort(key=lambda b:b[:2]); print(a,len(V),[b[:2] for b in B[:8]],PR[B[0][1]]); bat.show(a,B[0][2],600); open(S+('/gm/u2_%s.cpp' if B[0][0]==0 else '/keep/hw_%s.cpp')%a,'w').write(V[B[0][1]])
V=[];W=[];X=[];PR=[]
for t0,t1,t2,t3 in itertools.product(('u32','int'),repeat=4):
 for lp in ('for (T i = 0; i < n; i++, q += sz)','for (T i = 0; i != n; i++, q += sz)','for (T i = 0; i < m_0; i++, q += sz)'):
  for sgn in ('u32 sz','int sz'):
   for mm in (0,1):
    ty=t2
    b='m_16 = o; m_12 = sz; m_4 = (u32)mem; m_8 = (Es*)mem; m_0 = n; Es* s = (Es*)mem; char* q = (char*)mem + al(n * 12, 128); %s { s[i].m_0 = (u32)q; s[i].m_4 = 0; s[i].m_8 = 0; } TR((u32)q <= (u32)mem + tot)'%lp.replace('T',t2)
    if mm: b=b.replace('Es* s = (Es*)mem; ','').replace('s[i]','m_8[i]')
    hh=h.replace('u32 m_0; u32 m_4; Es*',t3+' m_0; u32 m_4; Es*').replace('Bq(u32 mem, u32 sz, u32 n, u32 tot);','Bq(u32 mem, u32 sz, %s n, u32 tot);'%t1).replace('Bq(u32 sz, u32 n);','Bq(u32 sz, %s n); void in(u32 mem, %s, %s n, u32 tot, bool o) { %s }'%(t1,sgn,t2,b)).replace('Fq(u32 mem, u32 sz, u32 n, u32 tot);','Fq(u32 mem, u32 sz, %s n, u32 tot);'%t0).replace('Fq(u32 sz, u32 n);','Fq(u32 sz, %s n);'%t0)
    c={'u32':'j','int':'i'}[t0]
    V.append(hh+'\ninline Bq::Bq(u32 mem, u32 sz, %s n, u32 tot) { in(mem, sz, n, tot, 0); }\nFq::Fq(u32 mem, u32 sz, %s n, u32 tot) : Bq(mem, sz, n, tot) { stub_00b32aec(this, n); }\n// as ._ZN2FqC1Ejj%sj 00b34024\n'%(t1,t0,c))
    z='m_20 = n * al(sz, 128) + al(n * 12, 128); in(fn_00b2e4dc(al(m_20, 128), 128), sz, n, m_20, 1);'
    W.append(hh+'\ninline Bq::Bq(u32 sz, %s n) { %s }\nFq::Fq(u32 sz, %s n) : Bq(sz, n) { stub_00b32aec(this, n); }\n// as ._ZN2FqC1Ej%s 00b33f08\n'%(t1,z,t0,c))
    X.append(hh+'\nBq::Bq(u32 sz, %s n) { %s }\n// as ._ZN2BqC1Ej%s 00b33dfc\n'%(t1,z,{'u32':'j','int':'i'}[t1])); PR.append((t0,t1,t2,t3,lp,sgn,mm))
go2('00b34024',V,PR); go2('00b33f08',W,PR); go2('00b33dfc',X,PR)
