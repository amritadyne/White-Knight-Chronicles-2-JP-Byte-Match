import itertools
t=open(__import__('os').environ['S']+'/u2/qb6.py').read().split("V=[];W=[];X=[]")[0]
exec(t)
def go2(a,V,PR):
  B=[]
  for i in range(0,len(V),60):
    r,D=bat.score(a,V[i:i+60],fl=['-O2']); B+=[(x,i+j,D.get(j) if hasattr(D,'get') else D[j]) for j,x in enumerate(r)]
  B.sort(key=lambda b:b[:2]); print(a,len(V),[b[:2] for b in B[:8]],PR[B[0][1]]); bat.show(a,B[0][2],600); open(S+('/gm/u2_%s.cpp' if B[0][0]==0 else '/keep/hw_%s.cpp')%a,'w').write(V[B[0][1]])
V=[];W=[];X=[];PR=[]
TT=['stub_00b32aec(this, n);','stub_00b32aec(this, (int)n);','ii(this, n);','u32 k = n; stub_00b32aec(this, k);','iu(this, n);','stub_00b32aec(this, m_0);','st6(this, n);','st7(this, n);']
XT='static void __attribute__((noinline)) st6(Fq*, int) __asm__(".stub_x6"); static void __attribute__((noinline)) st6(Fq*, int) { __asm__ volatile ("" : : : "memory"); }\nstatic int __attribute__((noinline)) st7(Fq*, u32) __asm__(".stub_x7"); static int __attribute__((noinline)) st7(Fq*, u32) { __asm__ volatile ("" : : : "memory"); return 0; }\nstatic inline void ii(Fq* p, int n) { stub_00b32aec(p, n); }\nstatic inline void iu(Fq* p, u32 n) { stub_00b32aec(p, n); }\n'
for (t0,t1,t2,t3),lp,sgn,TA in itertools.product(list(itertools.product(('u32','int'),repeat=4)),('for (T i = 0; i < n; i++, q += sz)','for (T i = 0; i != n; i++, q += sz)'),('u32 sz',),TT):
 if 1:
  if 1:
   for mm in (0,):
    ty=t2
    b='m_16 = o; m_12 = sz; m_4 = (u32)mem; m_8 = (Es*)mem; m_0 = n; Es* s = (Es*)mem; char* q = (char*)mem + al(n * 12, 128); %s { s[i].m_0 = (u32)q; s[i].m_4 = 0; s[i].m_8 = 0; } TR((u32)q <= (u32)mem + tot)'%lp.replace('T',t2)
    if mm: b=b.replace('Es* s = (Es*)mem; ','').replace('s[i]','m_8[i]')
    hh=h.replace('u32 m_0; u32 m_4; Es*',t3+' m_0; u32 m_4; Es*').replace('Bq(u32 mem, u32 sz, u32 n, u32 tot);','Bq(u32 mem, u32 sz, %s n, u32 tot);'%t1).replace('Bq(u32 sz, u32 n);','Bq(u32 sz, %s n); void in(u32 mem, %s, %s n, u32 tot, bool o) { %s }'%(t1,sgn,t2,b)).replace('Fq(u32 mem, u32 sz, u32 n, u32 tot);','Fq(u32 mem, u32 sz, %s n, u32 tot);'%t0).replace('Fq(u32 sz, u32 n);','Fq(u32 sz, %s n);'%t0)
    c={'u32':'j','int':'i'}[t0]
    V.append((hh+'\n'+XT+'inline Bq::Bq(u32 mem, u32 sz, %s n, u32 tot) { in(mem, sz, n, tot, 0); }\nFq::Fq(u32 mem, u32 sz, %s n, u32 tot) : Bq(mem, sz, n, tot) { @@TA }\n// as ._ZN2FqC1Ejj%sj 00b34024\n'%(t1,t0,c)).replace('@@TA',TA))
    z='m_20 = n * al(sz, 128) + al(n * 12, 128); in(fn_00b2e4dc(al(m_20, 128), 128), sz, n, m_20, 1);'
    W.append((hh+'\n'+XT+'inline Bq::Bq(u32 sz, %s n) { %s }\nFq::Fq(u32 sz, %s n) : Bq(sz, n) { @@TA }\n// as ._ZN2FqC1Ej%s 00b33f08\n'%(t1,z,t0,c)).replace('@@TA',TA))
    X.append(hh+'\nBq::Bq(u32 sz, %s n) { %s }\n// as ._ZN2BqC1Ej%s 00b33dfc\n'%(t1,z,{'u32':'j','int':'i'}[t1])); PR.append((t0,t1,t2,t3,lp,sgn,mm,TA))
go2('00b34024',V,PR); go2('00b33f08',W,PR)
