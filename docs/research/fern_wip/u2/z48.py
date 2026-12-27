exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
t=open(S+'/u2/z41.py').read(); exec(t[t.index("t=open"):t.index("AL={")])
LV=LS%'void*'
O=[];N=[]
for rt in ('void','int','char*'):
 for ar in ('Hd*, char*, int, int','Hd*, void*, int, u32','Ls*, char*, int, int','void*, void*, int, int','Hd*, const char*, int, int','Hd*, Bt*, int, int'):
  for al in ('char* fn_00aa6780(int, int)','void* fn_00aa6780(int, int)','Bt* fn_00aa6780(int, int)'):
   for m in ('char*','Bt*','void*'):
    for zz in ('0','(void)0'):
     H='struct Bt { Ls l; int z[10]; }; struct Gq { int m_0; Hd m_4; Hd m_20; Q m_36; int m_40; Hd m_44; Q m_60; int m_64; int m_68; }; Gq g_01538acc_ = {1};\n'.replace('Q m_',m+' m_')
     c=ar.split(', ')
     cv='(%s)'%c[1]
     h0='(%s)&G.m_20'%c[0]; h1='(%s)&G.m_44'%c[0]
     b='fn_00bc80a0(&G, 0, 72); fn_00aa5bb0((void*)c, "sgx-seq-nslot", &G.m_40, 128); fn_00aa5bb0((void*)c, "sgx-seq-nunit", &G.m_64, 128); '
     b+='G.m_36 = (Q)fn_00aa6780(G.m_40 * 48, 1); if (G.m_36) { in0(&G.m_4); in0(&G.m_20); fn_00aa4abc(H0, CVG.m_36, G.m_40, 48); G.m_60 = (Q)fn_00aa6780(G.m_64 * 140, 1); if (G.m_60) { in0(&G.m_44); fn_00aa4abc(H1, CVG.m_60, G.m_64, 140); G.m_0 = 1; return 1; } }'.replace('H0',h0).replace('H1',h1).replace('CV',cv).replace('(Q)','(%s)'%m)
     b+=' if (G.m_60) fn_00aa47f0(G.m_60); if (G.m_36) fn_00aa47f0(G.m_36); return 0;'
     h='struct Bt;\n'+LV.replace('int fn_00aa4abc(Hd*, char*, int, int)',rt+' fn_00aa4abc(%s)'%ar).replace('char* fn_00aa6780(int, int)',al)+IHN+H
     if zz!='0': h=h.replace('int fn_00aa5bb0','void fn_00aa5bb0')
     O.append((h,b.replace('G.','g_01538acc_.').replace('&G,','&g_01538acc_,'))); N.append((rt,ar,al,m,zz))
G('00a9b854','int c','i',O,'int',w=1300)
sc,D=bat.score('00a9b854',['#include "wkc2.h"\n'+h+'int f(int c) { %s }\n// as ._Z1fi 00a9b854\n'%b for h,b in O]);
from collections import Counter
print(Counter(sc)); m=min(sc); print([N[i] for i in range(len(sc)) if sc[i]==m][:5])
