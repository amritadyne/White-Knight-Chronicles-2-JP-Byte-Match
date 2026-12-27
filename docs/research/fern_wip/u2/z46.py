exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
t=open(S+'/u2/z41.py').read(); exec(t[t.index("t=open"):t.index("AL={")])
LV=LS%'void*'
W=''
i0='h->l.p = h->l.n = &h->l; h->m_8 = -1; h->m_12 = 0; '
for k,(b) in enumerate(['char* b','void* b','u32 b']):
  c='(char*)b' if k else 'b'
  W+='static inline void w%d(Hd* h, %s, int n, int z) { fn_00aa4abc(h, %s, n, z); }\n'%(k,b,c)
  W+='static inline void x%d(Hd* h, %s, int n, int z) { %s fn_00aa4abc(h, %s, n, z); }\n'%(k,b,i0,c)
  W+='static inline void y%d(Hd* u, Hd* h, %s, int n, int z) { in0(u); in0(h); fn_00aa4abc(h, %s, n, z); }\n'%(k,b,c)
W+='struct Pl { Hd u; Hd f; char* b; int n; };\nstatic inline void z0(Pl* p, int z) { in0(&p->u); in0(&p->f); fn_00aa4abc(&p->f, p->b, p->n, z); }\nstatic inline bool z1(Pl* p, int z) { p->b = fn_00aa6780(p->n * z, 1); if (!p->b) return false; in0(&p->u); in0(&p->f); fn_00aa4abc(&p->f, p->b, p->n, z); return true; }\n'
H='struct Gq { int m_0; Hd m_4; Hd m_20; char* m_36; int m_40; Hd m_44; char* m_60; int m_64; int m_68; }; Gq g_01538acc_ = {1};\n'
O=[]
st=['in0(&G.m_4); in0(&G.m_20); fn_00aa4abc(&G.m_20, G.m_36, G.m_40, 48); ','in0(&G.m_4); { int n = G.m_40; in0(&G.m_20); fn_00aa4abc(&G.m_20, G.m_36, n, 48); } ','z0((Pl*)&G.m_4, 48); ']
for k in range(3):
  c=['','','(u32)'][k]
  st+=['in0(&G.m_4); in0(&G.m_20); w%d(&G.m_20, %sG.m_36, G.m_40, 48); '%(k,c),'in0(&G.m_4); x%d(&G.m_20, %sG.m_36, G.m_40, 48); '%(k,c),'y%d(&G.m_4, &G.m_20, %sG.m_36, G.m_40, 48); '%(k,c)]
for s1 in st:
  for q in (0,1):
    b='fn_00bc80a0(&G, 0, 72); fn_00aa5bb0((void*)c, "sgx-seq-nslot", &G.m_40, 128); fn_00aa5bb0((void*)c, "sgx-seq-nunit", &G.m_64, 128); '
    b+='G.m_36 = fn_00aa6780(G.m_40 * 48, 1); if (G.m_36) { '+s1+'G.m_60 = fn_00aa6780(G.m_64 * 140, 1); if (G.m_60) { in0(&G.m_44); fn_00aa4abc(&G.m_44, G.m_60, G.m_64, 140); G.m_0 = 1; return 1; } }'
    if q: b=b.replace('G.m_36 = fn_00aa6780(G.m_40 * 48, 1); if (G.m_36) { '+s1,'if (z1((Pl*)&G.m_4, 48)) { ')
    b+=' if (G.m_60) fn_00aa47f0(G.m_60); if (G.m_36) fn_00aa47f0(G.m_36); return 0;'
    O.append((LV+IHN+W+H,b.replace('G.','g_01538acc_.').replace('&G,','&g_01538acc_,')))
G('00a9b854','int c','i',O,'int',w=1300)
sc,D=bat.score('00a9b854',['#include "wkc2.h"\n'+h+'int f(int c) { %s }\n// as ._Z1fi 00a9b854\n'%b for h,b in O]); print(sc)
