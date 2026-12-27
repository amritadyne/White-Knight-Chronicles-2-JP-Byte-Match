exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
t=open(S+'/u2/z41.py').read(); exec(t[t.index("t=open"):t.index("AL={")])
LV=LS%'void*'
O=[];N=[]
H='struct Bt { Ls l; int a, b; }; struct Gq { int m_0; Hd m_4; Hd m_20; Q m_36; int m_40; Hd m_44; Q m_60; int m_64; int m_68; }; Gq g_01538acc_ = {1};\n'
TS=['{ T p = (T)CALL; G.X = (Q)p; if (p) { BODY } }','{ T p = (T)CALL; G.X = (Q)p; if (G.X) { BODY } }','T p; p = (T)CALL; G.X = (Q)p; if (p != 0) { BODY }','if ((G.X = (Q)(T)CALL)) { BODY }','G.X = (Q)(T)CALL; if (G.X != 0) { BODY }','{ T p = (T)CALL; G.X = (Q)p; if (p) { BODP } }']
for Q in ('char*','Bt*','u32'):
 for R in ('char*','void*'):
  for P in ('char*','void*','u32'):
   for T in ('char*','void*','u32','int','Bt*'):
    for ti,ts in enumerate(TS):
     for ii in ((0,0,0),(1,0,1),(4,0,4)):
      def A(X,n,z,body):
        r=ts
        if 'BODP' in r: r=r.replace('BODP','BODY'); body=body.replace('G.%s,'%X,'p,',1)
        r=r.replace('BODY',body)
        return r.replace('G.X','G.'+X,3).replace('T p','T p'+X).replace('p;','p%s;'%X) if 0 else r.replace('CALL','fn_00aa6780(G.%s * %d, 1)'%(n,z),1).replace('G.X','G.'+X) 
      b='fn_00bc80a0(&G, 0, 72); fn_00aa5bb0((void*)c, "sgx-seq-nslot", &G.m_40, 128); fn_00aa5bb0((void*)c, "sgx-seq-nunit", &G.m_64, 128); '
      inner=A('m_60','m_64',140,'in%d(&G.m_44); fn_00aa4abc(&G.m_44, (P)G.m_60, G.m_64, 140); G.m_0 = 1; return 1;'%ii[2])
      b+=A('m_36','m_40',48,'in%d(&G.m_4); in%d(&G.m_20); fn_00aa4abc(&G.m_20, (P)G.m_36, G.m_40, 48); '%ii[:2]+inner)
      b+=' if (G.m_60) fn_00aa47f0((void*)G.m_60); if (G.m_36) fn_00aa47f0((void*)G.m_36); return 0;'
      hh=LV.replace('char* fn_00aa6780',R+' fn_00aa6780').replace('Hd*, char*','Hd*, '+P)
      hh='struct Bt;\n'+hh+IHN+H.replace('Q m_',Q+' m_')
      O.append((hh,b.replace('(Q)','(%s)'%Q).replace('(T)','(%s)'%T).replace('T p','%s p'%T).replace('(P)','(%s)'%P).replace('G.','g_01538acc_.').replace('&G,','&g_01538acc_,'))); N.append((Q,R,P,T,ti,ii))
G('00a9b854','int c','i',O,'int',w=1300)
sc,D=bat.score('00a9b854',['#include "wkc2.h"\n'+h+'int f(int c) { %s }\n// as ._Z1fi 00a9b854\n'%b for h,b in O])
from collections import Counter
print(sorted(Counter(sc).items())[:20])
for v in sorted(set(sc))[:3]: print(v,[N[i] for i in range(len(sc)) if sc[i]==v][:8])
