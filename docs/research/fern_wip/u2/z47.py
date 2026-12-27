exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
t=open(S+'/u2/z41.py').read(); exec(t[t.index("t=open"):t.index("AL={")])
LV=LS%'void*'
H='struct Gq { int m_0; Hd m_4; Hd m_20; char* m_36; int m_40; Hd m_44; char* m_60; int m_64; int m_68; }; Gq g_01538acc_ = {1};\n'
import itertools
a='G.m_4.l.p = G.m_4.l.n = &G.m_4.l;'; b_='G.m_20.l.p = G.m_20.l.n = &G.m_20.l;'
parts=[a,b_,'G.m_4.m_8 = -1; G.m_4.m_12 = 0;','G.m_20.m_8 = -1; G.m_20.m_12 = 0;']
st=[' '.join(p) for p in itertools.permutations(parts)]
pr=['','Ls* q = &G.m_20.l; ','Hd* q = &G.m_20; ','Ls* o = &G.m_4.l; Ls* q = &G.m_20.l; ']
O=[];N=[]
for i,s1 in enumerate(st):
  for j,p in enumerate(pr):
   for call in ('fn_00aa4abc(&G.m_20, G.m_36, G.m_40, 48); ','char* bf = G.m_36; fn_00aa4abc(&G.m_20, bf, G.m_40, 48); '):
    x=s1
    if j in(1,3): x=x.replace('= &G.m_20.l','= q')
    if j==2: x=x.replace('= &G.m_20.l','= &q->l')
    if j==3: x=x.replace('= &G.m_4.l','= o')
    b='fn_00bc80a0(&G, 0, 72); fn_00aa5bb0((void*)c, "sgx-seq-nslot", &G.m_40, 128); fn_00aa5bb0((void*)c, "sgx-seq-nunit", &G.m_64, 128); '
    b+='G.m_36 = fn_00aa6780(G.m_40 * 48, 1); if (G.m_36) { '+p+x+call+'G.m_60 = fn_00aa6780(G.m_64 * 140, 1); if (G.m_60) { in0(&G.m_44); fn_00aa4abc(&G.m_44, G.m_60, G.m_64, 140); G.m_0 = 1; return 1; } }'
    b+=' if (G.m_60) fn_00aa47f0(G.m_60); if (G.m_36) fn_00aa47f0(G.m_36); return 0;'
    O.append((LV+IHN+H,b.replace('G.','g_01538acc_.').replace('&G,','&g_01538acc_,'))); N.append((i,j))
G('00a9b854','int c','i',O,'int',w=1300)
sc,D=bat.score('00a9b854',['#include "wkc2.h"\n'+h+'int f(int c) { %s }\n// as ._Z1fi 00a9b854\n'%b for h,b in O]); print(sc)
for i in range(len(O)):
  L=D[i]
  k=[n for n,x in enumerate(L) if x=='mr r4,r3']
  if len(k)>1: print(i,N[i],sc[i]); 
