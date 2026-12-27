exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
LS='struct Ls { Ls *n, *p; }; struct Hd { Ls l; int m_8; int m_12; };\nextern "C" { void* fn_00bc80a0(void*, int, u32); int fn_00aa5bb0(%s, const char*, int*, int); char* fn_00aa6780(int, int); int fn_00aa4abc(Hd*, char*, int, int); void fn_00aa47f0(void*); void fn_00a80500(); }\n'
IH=['static inline void in(Hd* h) { h->l.p = h->l.n = &h->l; h->m_8 = -1; h->m_12 = 0; }\n','static inline void in(Hd* h) { h->l.n = h->l.p = &h->l; h->m_8 = -1; h->m_12 = 0; }\n','static inline void in(Hd* h) { h->m_8 = -1; h->m_12 = 0; h->l.p = h->l.n = &h->l; }\n']
f=open(S+'/keep/hj_00a97090.cpp').read()
O=[]
for pt,ca in (('void*','(void*)cfg'),('const char*','(const char*)cfg'),('int','(int)cfg')):
 for sg in ('u32','int'):
  x=f.replace('void fn_00aa5bb0(','int fn_00aa5bb0(').replace('void fn_00bc80a0','void* fn_00bc80a0').replace('fn_00aa5bb0(u32,','fn_00aa5bb0(%s,'%pt).replace('fn_00aa5bb0(cfg','fn_00aa5bb0(%s'%ca).replace('f(u32 cfg)','f(%s cfg)'%sg)
  if sg=='int': x=x.replace('_Z1fj','_Z1fi')
  O.append(x)
s,D=bat.score('00a97090',O); print(s); 
if 0 in s: open(S+'/gm/u2_00a97090.cpp','w').write(O[s.index(0)])
def pool(L,F,buf,n,sz,order,mul=None):
    i={'fu':'in(&G.%s); in(&G.%s); '%(F,L),'uf':'in(&G.%s); in(&G.%s); '%(L,F)}[order]
    return i+'fn_00aa4abc(&G.%s, G.%s, G.%s, %d); '%(F,buf,n,sz)
O=[]
H='struct Gq { int m_0; Hd m_4; Hd m_20; char* m_36; int m_40; Hd m_44; char* m_60; int m_64; int m_68; }; Gq g_01538acc_ = {1};\n'
for ih in IH:
 for order in ('fu','uf'):
  for gt in (0,1,2):
   for ns in ('G.m_36 = fn_00aa6780(G.m_40 * 48, 1); ',):
    b='fn_00bc80a0(&G, 0, 72); fn_00aa5bb0((void*)c, "sgx-seq-nslot", &G.m_40, 128); fn_00aa5bb0((void*)c, "sgx-seq-nunit", &G.m_64, 128); '
    A='G.m_36 = fn_00aa6780(G.m_40 * 48, 1); '; B='G.m_60 = fn_00aa6780(G.m_64 * 140, 1); '
    P1=pool('m_4','m_20','m_36','m_40',48,order); P2='in(&G.m_44); fn_00aa4abc(&G.m_44, G.m_60, G.m_64, 140); G.m_0 = 1; return 1; '
    F='if (G.m_60) fn_00aa47f0(G.m_60); if (G.m_36) fn_00aa47f0(G.m_36); return 0;'
    b+={0:A+'if (G.m_36) { '+P1+B+'if (G.m_60) { '+P2+'} } '+F,1:A+'if (!G.m_36) goto e; '+P1+B+'if (!G.m_60) goto e; '+P2+'e: '+F,2:'do { '+A+'if (!G.m_36) break; '+P1+B+'if (!G.m_60) break; '+P2+'} while (0); '+F}[gt]
    O.append((LS%'void*'+ih+H,b.replace('G.','g_01538acc_.').replace('&G,','&g_01538acc_,')))
G('00a9b854','int c','i',O,'int',w=1300)
sc,D=bat.score('00a9b854',['#include "wkc2.h"\n'+h+'int f(int c) { %s }\n// as ._Z1fi 00a9b854\n'%b for h,b in O]); print(sc)
H='struct Fb { Fb* n; char z[12]; }; struct Gf { int m_0; Fb* m_4; int m_8, m_12; Fb* m_16; char* m_20; int m_24; Hd m_28; Hd m_44; char* m_60; int m_64; Hd m_68; Hd m_84; }; Gf g_01534b84_ = {1};\n'+stub('void','stub_00a80500','')
O=[]
for ih in IH:
 for order in ('fu','uf'):
  for gt in (0,1):
   for lp in ('for (int i = 0; i < G.m_8; i++) { Fb* b = &G.m_4[i]; b->n = G.m_16; G.m_16 = b; }','int k = G.m_8; for (int i = 0; i < k; i++) { G.m_4[i].n = G.m_16; G.m_16 = &G.m_4[i]; }','for (int i = 0; i < G.m_8; i++) { G.m_4[i].n = G.m_16; G.m_16 = &G.m_4[i]; }'):
    b='if (G.m_0) return 1; fn_00bc80a0(&G, 0, 100); fn_00aa5bb0((void*)c, "sgx-filestr-nslot", &G.m_64, 64); fn_00aa5bb0((void*)c, "sgx-filestr-nbranch", &G.m_8, G.m_64); fn_00aa5bb0((void*)c, "sgx-filestr-nmem", &G.m_24, G.m_64); '
    b+='G.m_0 = 1; G.m_4 = (Fb*)fn_00aa6780(G.m_8 * 16, 1); if (G.m_4) { '+lp+' G.m_12 = G.m_8; G.m_20 = fn_00aa6780(G.m_24 * 36, 1); if (G.m_20) { '+pool('m_28','m_44','m_20','m_24',36,order)+'G.m_60 = fn_00aa6780(G.m_64 * 32, 1); if (G.m_60) { '+pool('m_68','m_84','m_60','m_64',32,order)+'return 1; } } } stub_00a80500(); return 0;'
    O.append((LS%'void*'+ih+H,b.replace('G.','g_01534b84_.').replace('&G,','&g_01534b84_,')))
G('00a8080c','int c','i',O,'int',w=1300)
sc,D=bat.score('00a8080c',['#include "wkc2.h"\n'+h+'int f(int c) { %s }\n// as ._Z1fi 00a8080c\n'%b for h,b in O]); print(sc)
