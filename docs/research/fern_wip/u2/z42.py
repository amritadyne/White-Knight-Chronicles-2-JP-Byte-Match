exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
t=open(S+'/u2/z41.py').read(); exec(t[t.index("t=open"):t.index("AL={")])
LV=LS%'void*'
O=[];N=[]
H='struct Bt { Ls l; int a, b; }; struct Gq { int m_0; Hd m_4; Hd m_20; Q m_36; int m_40; Hd m_44; Q m_60; int m_64; int m_68; }; Gq g_01538acc_ = {1};\n'
for Q in ('char*','u32','int','Bt*'):
 for R in ('char*','void*','u32','int'):
  for P in ('char*','u32','void*','Bt*'):
   for conv in ('(Q)','(Q)(u32)','(Q)(int)'):
    for od in (0,1):
     for tst in ('G.X','p'):
      x='in4(&G.m_20); ' ; y='in0(&G.m_4); '
      def A(X,n,z,body):
        if tst=='p': return '{ Q p = %sfn_00aa6780(G.%s * %d, 1); G.%s = p; if (p) { %s } }'%(conv,n,z,X,body)
        return 'G.%s = %sfn_00aa6780(G.%s * %d, 1); if (G.%s) { %s }'%(X,conv,n,z,X,body)
      b='fn_00bc80a0(&G, 0, 72); fn_00aa5bb0((void*)c, "sgx-seq-nslot", &G.m_40, 128); fn_00aa5bb0((void*)c, "sgx-seq-nunit", &G.m_64, 128); '
      b+=A('m_36','m_40',48,(x+y if od else y+x)+'fn_00aa4abc(&G.m_20, (P)G.m_36, G.m_40, 48); '+A('m_60','m_64',140,'in4(&G.m_44); fn_00aa4abc(&G.m_44, (P)G.m_60, G.m_64, 140); G.m_0 = 1; return 1;'))
      b+=' if (G.m_60) fn_00aa47f0((void*)G.m_60); if (G.m_36) fn_00aa47f0((void*)G.m_36); return 0;'
      hh=LV.replace('char* fn_00aa6780',R+' fn_00aa6780').replace('Hd*, char*','Hd*, '+P)
      hh='struct Bt;\n'+hh+IHN+H.replace('Q m_',Q+' m_')
      O.append((hh,b.replace('(Q)','(%s)'%Q).replace('Q p','%s p'%Q).replace('(P)','(%s)'%P).replace('G.','g_01538acc_.').replace('&G,','&g_01538acc_,'))); N.append((Q,R,P,conv,od,tst))
G('00a9b854','int c','i',O,'int',w=1300)
sc,D=bat.score('00a9b854',['#include "wkc2.h"\n'+h+'int f(int c) { %s }\n// as ._Z1fi 00a9b854\n'%b for h,b in O])
from collections import Counter
print(Counter(sc).most_common(20))
for v in sorted(set(sc))[:4]: print(v,[N[i] for i in range(len(sc)) if sc[i]==v][:12])
