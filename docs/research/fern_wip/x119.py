import os,re,itertools,bat,kp,ast
S=os.environ['S']; L='/home/user/land/src/game/'
def go(a,O,show=900):
    r,D=bat.score(a,O); k=min(range(len(r)),key=lambda i:r[i]); print(a,r[:60],k,getattr(bat.comp,'err','')[:400] if r[k]>900 else '')
    if r[k]<999: open(S+'/keep/hj_%s.cpp'%a,'w').write(O[k])
    if r[k]==0: print(kp.keep(a,O[k]))
    elif r[k]<999: bat.show(a,D[k],show)
def rd(f,s=''):
    t=open(L+f).read(); t=re.sub(r'(?m)^(#include "wkc2|//).*\n','',t); return re.sub(r'_00[0-9a-f]{6}\b','',t) if s=='' else t
# 00c93590
g=open(L+'hkReferencedObject_5_getmember.cpp').read(); m=re.search(r'struct hkClass \{.*?\n\};',g,re.S); print(m and m[0][:600])
H='struct Mb { int z[6]; };\nstruct Cl { const char* nm; const Cl* par; int s; int z[3]; const Mb* m; int n; int ni() const { int r = 0; const Cl* p = this; do { r += p->n; p = p->par; } while (p); return r; } };\n'
O=[]
for loop in ['int n = c->n; for (const Cl* p = c->par; p; p = p->par) n += p->n;','int n = c->n; const Cl* p = c->par; while (p) { n += p->n; p = p->par; }']:
  for l in ['int k = i - n; k = c->n + k;','int k = i - n; k += c->n;','i -= n; i += c->n; int k = i;','int k = c->n + (i - n);']:
    for lp in ['const Cl* q = c; while (k < 0) { q = q->par; if (!q) return &c->m[0]; k += q->n; } return &q->m[k];','const Cl* q = c; for (;;) { if (k >= 0) return &q->m[k]; q = q->par; if (!q) break; k += q->n; } return &c->m[0];']:
      O.append(H+'const Mb* f(const Cl* c, int i) { %s %s %s }\n// as ._Z1fPK2Cli 00c93590\n'%(loop,l,lp))
for lp in ['int k = i - n; const Cl* q = c; while (q) { k += q->n; if (k >= 0) return &q->m[k]; q = q->par; } return &c->m[0];','int k = i - n; const Cl* q = c; do { k += q->n; if (k >= 0) return &q->m[k]; q = q->par; } while (q); return &c->m[0];','int k = i - n; for (const Cl* q = c; q; q = q->par) { k += q->n; if (k >= 0) return &q->m[k]; } return &c->m[0];']:
  for nn in ['int n = c->n; for (const Cl* p = c->par; p; p = p->par) n += p->n;','const Cl* p = c; int n = p->n; while (p->par) { p = p->par; n += p->n; }','int n = c->n; const Cl* p = c; while ((p = p->par)) { n += p->n; }']:
    O.append(H+'const Mb* f(const Cl* c, int i) { %s %s }\n// as ._Z1fPK2Cli 00c93590\n'%(nn,lp))
go('00c93590',[o.replace('int z[6]; };\nstruct Cl','int z[6]; };\nstruct Cl') for o in O])
# 00e05118/00e01540
H='struct Bo { char b; Bo(bool x) : b(x) {} };\nstruct WO { virtual ~WO(); int z[33]; WO(int) __asm__("fn_00e1fdfc"); };\ntemplate <class T> struct Ar { T* d; int n; int c; Ar() : d(0), n(0), c(0x80000000) {} };\n'
print(open(L+'../../tools/x').read() if 0 else '')
for a in ['00e05118','00e01540']:
    O=[]
    for z in [32,33,34]:
        O.append(H.replace('z[33]','z[%d]'%z)+'struct SP : WO { Ar<int> a, b; SP(int f) : WO(f) {} virtual ~SP(); };\nstruct Sm : SP { char y[176]; Ar<int> c; Sm(int f); virtual ~Sm(); };\nSm::Sm(int f) : SP(f) {}\n// as ._ZN2SmC1Ei %s\n'%a)
    go(a,O)
# 00dd32fc
t=open(L+'hk3_00dd3258.cpp').read(); t=re.sub(r'_00dd3258\b','',t); t=t[t.index('typedef vector float V4;') if 'typedef vector float V4;' in t else 0:]; t=t[:t.index('void FC::a(')]
t=re.sub(r'(?m)^(#include "wkc2|//).*\n','',t)
O=[]
for c in ['struct FT : Cl { u32 y[2]; hkV off; Cl* m_32; void a(const Ev& e); };']:
  for b in ['const hkV& on = o.n; p.q = vec_madd(on.q, vec_splat(on.q, 3), d.q); n.q = vec_xor(on.q, g_01219a90);']:
    for body in ['Ev t(e.b, e.a); t.c.fl2(e.c, off); m_32->c(t); m_4 = m_32->m_4;','Ev t(e.b, e.a); { const hkV& on = e.c.n; hkV p; p.q = vec_madd(off.q, vec_splat(on.q, 3), e.c.p.q); t.c.p = p; t.c.n.q = vec_xor(on.q, g_01219a90); } m_32->c(t); m_4 = m_32->m_4;','Ev t(e.b, e.a); { const hkV& on = e.c.n; const hkV& p = e.c.p; t.c.p.q = vec_madd(off.q, vec_splat(on.q, 3), p.q); t.c.n.q = vec_xor(on.q, g_01219a90); } m_32->c(t); m_4 = m_32->m_4;']:
      O.append('typedef unsigned int u32;\n'+t.replace('void fl(','void fl2(const Cp& o, const hkV& d) { const hkV& on = o.n; p.q = vec_madd(d.q, vec_splat(on.q, 3), o.p.q); n.q = vec_xor(on.q, g_01219a90); } void fl(')+c+'\nvoid FT::a(const Ev& e) { '+body+' }\n// as ._ZN2FT1aERK2Ev 00dd32fc\n')
go('00dd32fc',O,1200)
