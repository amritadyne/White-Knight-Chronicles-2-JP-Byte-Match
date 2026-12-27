t=open(__import__('os').environ['S']+'/u2/qc2.py').read().split("\nV=[];W=[]")[0]
exec(t)
t2_=open(S+'/u2/qc2.py').read(); exec(re.search(r'^TT=.*$',t2_,re.M)[0]); exec(re.search(r'^XT=.*$',t2_,re.M)[0])
W=[];X=[];PR=[];PX=[]
HO=['m_16 = 1; m_12 = sz; m_4 = (u32)mem; m_8 = (Es*)mem; m_0 = n;','m_4 = (u32)mem; m_8 = (Es*)mem; m_16 = 1; m_0 = n; m_12 = sz;']
for es in ('struct Es { char* m_0; char* m_4; u8 m_8; };','struct Es { char* m_0; int m_4; u8 m_8; };','struct Es { u32 m_0; int m_4; u8 m_8; };'):
 for t3 in ('u32','int'):
  for ho in HO:
   for lp in ('for (u32 i = 0; i < m_0; i++, q += m_12)','for (u32 i = 0; i < n; i++, q += m_12)','for (u32 i = 0; i < m_0; i++, q += sz)','u32 c = m_0; for (u32 i = 0; i < c; i++, q += m_12)','int c = m_0; for (int i = 0; i < c; i++, q += m_12)'):
    for tot in ('u32 tot = m_20; ',''):
     for sl in ('s','m_8'):
      b=ho+' Es* s = (Es*)mem; char* q = (char*)mem + al(n * 12, 128); %s { %s[i].m_0 = QQ; %s[i].m_4 = 0; %s[i].m_8 = 0; } TR((u32)q <= (u32)mem + %s)'%(lp,sl,sl,sl,'tot' if tot else 'm_20')
      b=b.replace('QQ','q' if 'char* m_0' in es else '(u32)q')
      z='m_20 = n * al(sz, 128) + al(n * 12, 128); '+('u32 mem = fn_00b2e4dc(al(m_20, 128), 128); ')+tot+b
      hh=h.replace('u32 m_0; u32 m_4; Es*',t3+' m_0; u32 m_4; Es*').replace('struct Es { u32 m_0; int m_4; u8 m_8; };',es)
      X.append(hh+'\nBq::Bq(u32 sz, u32 n) { %s }\n// as ._ZN2BqC1Ejj 00b33dfc\n'%z); PX.append((es,t3,ho,lp,tot,sl))
      for TA in TT[:1]+TT[2:3]:
       W.append((hh+'\n'+XT+'inline Bq::Bq(u32 sz, u32 n) { %s }\nFq::Fq(u32 sz, u32 n) : Bq(sz, n) { @@TA }\n// as ._ZN2FqC1Ejj 00b33f08\n'%z).replace('@@TA',TA)); PR.append(PX[-1]+(TA,))
go2('00b33dfc',X,PX); go2('00b33f08',W,PR)
