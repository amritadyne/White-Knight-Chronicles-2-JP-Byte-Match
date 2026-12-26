import po2
from po2 import *
c0={k:v[0] for k,v in o8.items()}
NW='''inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
struct MM : M { MM(const char* s) { fn_00adf308(this, s); } ~MM() { fn_00adfefc(this); } }; struct CC : C { CC(const char* s, const char* t, M* m) { fn_00adf134(this, s, t, m); } ~CC() { fn_00adf080(this); } };
'''
L=[];T=[]
for W in range(4):
  for new in (0,1,2):
    for K in (0,3,4,5):
      for X_ in (0,1):
        s=g12(dict(c0,W=o8['W'][W],B='if (n) fn_00adf308(n, n1);',K=o8['K'][K],X=o8['X'][X_]))
        if new:
            s=s.replace('static inline u32 cz(',NW+'static inline u32 cz(',1)
            if new==1:
                s=re.sub(r'M\* n = \(M\*\)(sg\.al->v0\([^;]*\)); if \(n\) fn_00adf308\(n, n1\);',r'M* n = new (\1) MM(n1);',s); s=re.sub(r'C\* n = \(C\*\)(sg\.al->v0\([^;]*\)); if \(n\) fn_00adf134\(n, n1, n2, m\);',r'C* n = new (\1) CC(n1, n2, m);',s)
            else:
                s=re.sub(r'M\* n = \(M\*\)(sg\.al->v0\([^;]*\)); if \(n\) fn_00adf308\(n, n1\);',r'void* q = \1; M* n = q ? new (q) MM(n1) : 0;',s); s=re.sub(r'C\* n = \(C\*\)(sg\.al->v0\([^;]*\)); if \(n\) fn_00adf134\(n, n1, n2, m\);',r'void* q = \1; C* n = q ? new (q) CC(n1, n2, m) : 0;',s)
        L.append(s);T.append((W,new,K,X_))
r,O=bat.score(a6,[x+'\n// as ._Z1f 0' for x in L])
o=sorted(range(len(L)),key=lambda i:r[i]); print([(r[i],T[i]) for i in o][:20]); i=o[0]; print(L[i][L[i].index('static inline M* mm') if 'mm(' in L[i] else -900:][:900]); bat.show(a6,O[i],1800)
print('=====')
B=L[:];TT=T[:];L=[];T=[]
b=[B[i] for i in o if r[i]<82][:12]; bt=[TT[i] for i in o if r[i]<82][:12]
D='extern G g __asm__("lbl_0153d238");'
for s,t in zip(b,bt):
  assert D in s
  for gi,gd in enumerate(['G g;','static G g;','extern G g __asm__("lbl_0153d238");\nstatic inline G& gg() { return g; }\n#define g gg()','struct GS { G* p; }; extern G g __asm__("lbl_0153d238"); static inline G* gp(G* x) { return x; }','volatile G g;','extern u32 ga[2] __asm__("lbl_0153d238");\n#define g (*(G*)ga)','extern volatile u32 ga[2] __asm__("lbl_0153d238");\n#define g (*(G*)ga)']):
    for q in range(3):
      x=s.replace(D,gd)
      if q==1: x=x.replace('t7(&h->m, n)','cas((volatile u32*)&h->m, 0, (u32)n)').replace('t7(&h->c, n)','cas((volatile u32*)&h->c, 0, (u32)n)').replace('t7(&g.m, n)','cas((volatile u32*)&g.m, 0, (u32)n)').replace('t7(&g.c, n)','cas((volatile u32*)&g.c, 0, (u32)n)')
      if q==2: x=x.replace('bool t7(T* volatile* p, T* n) {','bool t7(T* volatile* p, T* m) { T* n = m;')
      L.append(x); T.append((t,gi,q))
r,O=bat.score(a6,[x+'\n// as ._Z1f 0' for x in L])
o=sorted(range(len(L)),key=lambda i:r[i]); print([(r[i],T[i]) for i in o][:20]); i=o[0]; bat.show(a6,O[i],1800)
print('#####')
base=L[o[0]]; L=[]
casT={'M':('m','M'),'C':('c','C')}
def V(news,ks,use):
    s=base
    for t,f in (('M','m'),('C','c')):
        ct='MM(n1)' if t=='M' else 'CC(n1, n2, m)'
        dt='fn_00adfefc' if t=='M' else 'fn_00adf080'
        tg='0x10330103' if t=='M' else '0x10340103'
        s=re.sub(t+r'\* n = q \? new \(q\) '+re.escape(ct)+r' : 0;',lambda k:news.replace('CT',ct).replace('Y',t),s)
        s=re.sub(r'int o = n != 0; if \(unlikely\(!o\)\) continue; if \(likely\(t7\(&(g\.|h->)%s, n\)\)\) continue; if \(o\) \{ %s\(n\);'%(f,dt),lambda k:ks+' if (likely(%s)) continue; if (o) { %s((%s*)n);'%(use.replace('PP','&'+k[1]+f).replace('Y',t),dt,t),s)
        s=s.replace('v1(n, '+tg,'v1((void*)n, '+tg)
    return s
for n_ in ('Y* n = q ? new (q) CT : 0;','Y* n = new (q) CT;','u32 n = q ? (u32)new (q) CT : 0;','u32 n = (u32)new (q) CT;','int n = q ? (int)new (q) CT : 0;','int n = (int)new (q) CT;','Y* n = 0; if (q) n = new (q) CT;','if (q) new (q) CT; Y* n = (Y*)q;','if (q) new (q) CT; u32 n = (u32)q;','if (q) new (q) CT; int n = (int)q;','void* n = q ? new (q) CT : 0;','void* n = new (q) CT;'):
  for k in ('int o = n != 0; if (unlikely(!o)) continue;','bool o = n != 0; if (unlikely(!o)) continue;','bool o = n ? true : false; if (unlikely(!o)) continue;','int o = (n != 0); if (unlikely(o == 0)) continue;'):
    for u in ('t7(PP, (Y*)n)','cas((volatile u32*)PP, 0, (u32)n)','t1(PP, (Y*)n) == 0','t3(PP, (Y*)0, (Y*)n) == 0','casr((volatile u32*)PP, 0, (u32)n) == 0'): L.append(V(n_,k,u))
L=list(dict.fromkeys(L)); r,O=bat.score(a6,[x+'\n// as ._Z1f 0' for x in L])
o=sorted(range(len(L)),key=lambda i:r[i]); print([(r[i],i) for i in o][:20]); i=o[0]; bat.show(a6,O[i],1800); open('build/try/fx1_00aca0c8.cpp','w').write(L[i])
if r[i]==0: F.clear(); add(a6,L[i]); run(100)
