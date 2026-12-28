import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
s=rd('hk3_00dea398'); a='00dea528'; sy='_ZN11CI_00dea398D0Ev'; J=[(s,0)]
x=s.replace('CI_00dea398','CI_00dea528'); 
print(run(a,sy,J,HF))
i=s.index('struct CI_00dea398'); 
J=[(s[:i]+re.sub(r'(struct CI_00dea398[^{]*\{)',r'\1 void operator delete(void* p) { hkReferencedObject_00dea398* b = static_cast<hkReferencedObject_00dea398*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 44); } ',s[i:],count=1),1)]; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
# d7f4cc
a='00d7f4cc'; J=[]
tk=open(S+'/gm/hk3_00cc2e68.cpp').read(); tk=tk[:tk.index('extern __thread void* tls_a')]
for rt in ('struct R_X { virtual ~R_X() {} u16 sz, rc; };','struct R0_X { virtual ~R0_X() {} }; struct R_X : R0_X { u16 sz, rc; virtual ~R_X() {} };'):
 for sz in ('u32 z[2];',):
  for k in ('32','sizeof(T_X)'):
   J.append((('%s\nextern "C" void fn_00c8f930(Tk*, void*, int, int);\n%s\nstruct E_X { u32 z[12]; }; struct A_X { E_X* d; int n; int c; ~A_X() { if (c >= 0) fn_00c8f930(TM, d, (c & 0x3fffffff) * sizeof(E_X), 24); } };\nstruct T_X : R_X { %s A_X m_16; virtual ~T_X(); void operator delete(void* p) { TM->fe(11, p, 32); } };\nT_X::~T_X() {}\n'%(tk,rt,sz)).replace('X',a),(rt,k)))
sy='_ZN10T_%sD0Ev'%a; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
# e02e80
a='00e02e80'; s=rd('hk3_00e03230').replace('00e03230',a); i=s.index('void SP_%s::p('%a); J=[]
for b in ('m_160 = t;','Tf_X& u = m_160; u = t;','m_160.c[0].q = t.c[0].q; m_160.c[1].q = t.c[1].q; m_160.c[2].q = t.c[2].q; m_160.c[3].q = t.c[3].q;','Tf_X& u = m_160; for (int i = 0; i < 4; i++) u.c[i].q = t.c[i].q;','Tf_X& u = m_160; u.c[0].q = t.c[0].q; u.c[1].q = t.c[1].q; u.c[2].q = t.c[2].q; u.c[3].q = t.c[3].q;'):
  for u in ('m_16->x(m_160, m_8->m_116->m_32 * 0.5f, b);','m_16->x(t, m_8->m_116->m_32 * 0.5f, b);'):
    J.append(((s[:i].replace('void p(const hkV_%s& v, float r);'%a,'void p(const Tf_%s& t);'%a)+'void SP_X::p(const Tf_X& t) { %s Aa_X b; if (m_8) { %s sb(b); } }\n'%(b,u)).replace('_X','_'+a),(b,u)))
sy='_ZN11SP_%s1pERK11Tf_%s'%(a,a); R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
# a7db48
a='00a7db48'; J=[]
G='#include "wkc2.h"\nextern int g_0141b690_[]; extern u32 g_0143156c_[]; extern "C" int fn_00aa5d44(u32, const char*, int, const char*, ...);\n'
for th in ('int','void'):
 for e in ('if (p) return fn_00a7X(a, b, p, c);','if (p == 0) goto er; return fn_00a7X(a, b, p, c); er:'):
  J.append((G+'extern "C" { void* fn_00a96fd8(int, int); int fn_00a7X(int, int, void*, void*); }\nextern "C" int fn_00a7db48(int a, int b, void* c) { void* p = fn_00a96fd8(a, b); %s if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxbus.c", 2223, "unknown bus parameter request (%%d,%%d)\\n", a, b); return 0; }\n'%e,e))
R=run(a,'fn_'+a,J,['-O2']); keep(a,'fn_'+a,'u2',R,J)
a='00a7dc24'; J=[]
G+='extern "C" { int fn_00a94ce8(int, const char*, int*, int*, int*); int fn_00a95e00(const char*, int*, int*, int*, int*); int fn_00a7db48(int, int, void*); }\n'
for c in ('(id < 0 ? fn_00a95e00(n, &id, &t, &a, &b) : fn_00a94ce8(id, n, &t, &a, &b))','(id >= 0 ? fn_00a94ce8(id, n, &t, &a, &b) : fn_00a95e00(n, &id, &t, &a, &b))'):
 for t in ('if (CC && t == 17) return fn_00a7db48(id, a, c); LOG return -1;','int r = -1; if (CC && t == 17) r = fn_00a7db48(id, a, c); else { LOG } return r;','if (!CC || t != 17) { LOG return -1; } return fn_00a7db48(id, a, c);'):
  J.append((G+'extern "C" int fn_00a7dc24(int id, const char* n, void* c) { int t, a, b; %s }\n'%t.replace('CC',c).replace('LOG','if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxbus.c", 2256, "unknown bus parameter request name (%s)\\n", n);'),(c[:9],t[:20])))
R=run(a,'fn_'+a,J,['-O2']); keep(a,'fn_'+a,'u2',R,J)
a='00b33ab4'; J=[]
for b in ('u32 v = 0; *a = 0; u32 k = (t->w + 1) % t->n; if (t->r != k) { E* e = t->p + k; *c = k; *a = t->y; u32 q = e->a; *b = e->c; v = q; e->c = 0; }',):
  for m in ('lk(&t->m, 0); BB ul(&t->m); return v;','{ G g(&t->m); BB return v; }','void* m = &t->m; lk(m, 0); BB ul(m); return v;'):
    J.append(('#include "wkc2.h"\nextern "C" { int lk(void*, u64) __asm__("fn_0105af08"); int ul(void*) __asm__("fn_0105af28"); }\nstruct M { u32 z[6]; }; struct G { M* m; G(M* p) : m(p) { lk(m, 0); } ~G() { ul(m); } }; struct E { u32 a; int b; u8 c; }; struct T { u32 n; int x; E* p; u32 y; int z[2]; u32 w; u32 r; M m; };\nextern "C" u32 fn_00b33ab4(T* t, u32* a, u8* b, int* c) { %s }\n'%m.replace('BB',b),m))
for f in (['-O3'],['-O2'],['-O2','-fno-exceptions']):
  R=run(a,'fn_'+a,J,f); 
  if R[0][0]==0 or f[0]=='-O3': keep(a,'fn_'+a,'o3' if f==['-O3'] else 'u2' if f==['-O2'] else 'x2',R,J)
