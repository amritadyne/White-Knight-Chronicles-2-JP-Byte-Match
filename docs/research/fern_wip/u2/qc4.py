t=open(__import__('os').environ['S']+'/u2/qc2.py').read().split("\nV=[];W=[]")[0]
exec(t)
t2_=open(S+'/u2/qc2.py').read(); exec(re.search(r'^TT=.*$',t2_,re.M)[0]); exec(re.search(r'^XT=.*$',t2_,re.M)[0])
W=[];X=[];PR=[];PX=[]
HO=['m_16 = 1; m_12 = sz; m_4 = (u32)mem; m_8 = (Es*)mem; m_0 = n;','m_4 = (u32)mem; m_8 = (Es*)mem; m_16 = 1; m_0 = n; m_12 = sz;']
for t0,t1,t3 in itertools.product(('u32','int'),repeat=3):
 for ho in HO:
  for i,lp in enumerate(('for (T i = 0; i < n; i++, q += sz)','for (T i = 0; i != n; i++, q += sz)','for (T i = 0; i < n; i++, q += sz)|int','for (T i = 0; i < m_0; i++, q += sz)','for (T i = 0; i < n; i++, q += m_12)')):
   ty='int' if '|' in lp else 'u32'; lp=lp.split('|')[0].replace('T',ty)
   for tot in ('u32 tot = m_20; ','','u32 e_ = m_20; '):
    b=ho+' Es* s = (Es*)mem; char* q = (char*)mem + al(n * 12, 128); %s { s[i].m_0 = (u32)q; s[i].m_4 = 0; s[i].m_8 = 0; } TR((u32)q <= (u32)mem + %s)'%(lp,'tot' if ' tot' in tot else 'e_' if 'e_' in tot else 'm_20')
    z='m_20 = n * al(sz, 128) + al(n * 12, 128); '+('u32 mem = fn_00b2e4dc(al(m_20, 128), 128); ')+tot+b
    hh=h.replace('u32 m_0; u32 m_4; Es*',t3+' m_0; u32 m_4; Es*').replace('Bq(u32 sz, u32 n);','Bq(u32 sz, %s n);'%t1).replace('Fq(u32 sz, u32 n);','Fq(u32 sz, %s n);'%t0)
    if t0=='u32': X.append(hh+'\nBq::Bq(u32 sz, %s n) { %s }\n// as ._ZN2BqC1Ej%s 00b33dfc\n'%(t1,z,{'u32':'j','int':'i'}[t1])); PX.append((t1,t3,ho,lp,tot))
    for TA in TT[:5]:
     W.append((hh+'\n'+XT+'inline Bq::Bq(u32 sz, %s n) { %s }\nFq::Fq(u32 sz, %s n) : Bq(sz, n) { @@TA }\n// as ._ZN2FqC1Ej%s 00b33f08\n'%(t1,z,t0,{'u32':'j','int':'i'}[t0])).replace('@@TA',TA)); PR.append((t0,t1,t3,ho,lp,tot,TA))
go2('00b33dfc',X,PX); go2('00b33f08',W,PR)
