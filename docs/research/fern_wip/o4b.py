import o4a; from o4a import *
OLD=dict(C); C.clear()
for a in ('00ca6ac0','00ca69a0'):
  C[a]=[(l+k,s.replace('int ext;',e).replace('if (!ext)',c)) for l,s in OLD[a] for k,e,c in (('p','void* ext;','if (!ext)'),('q','int ext;','if (ext) return;'),('r','bool ext;','if (!ext)'))]
  C[a]+=[(l+'f',s.replace('~M0() {} };','~M0() {} };').replace('{ fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((B*)p)->size','{ B* q = (B*)p; fn_00c8f930(tls_00bdd1b0_0.f_0, q, q->size')) for l,s in C[a]]
C['00e80cb0']=[]
for l,s in OLD['00e80cb0']:
  if l[0]!='0' or l[1] not in 'pn': continue
  C['00e80cb0'].append((l+'1',s.replace('case 2: case 6: case 10: case 14: {','case 2: case 6: case 10: case 14: X1: {')))
  body=s[s.index('switch ('):s.index('case 2')]
  C['00e80cb0'].append((l+'2',s.replace(body,'u32 kk = s->k; switch (kk) { ')))
  C['00e80cb0'].append((l+'3',s.replace(body,'int kk = s->k; switch (kk) { ')))
  C['00e80cb0'].append((l+'4',s.replace(body,'u8 kk = s->k; switch (kk) { ').replace('u8 k, b;','u8 k, b;')))
  C['00e80cb0'].append((l+'5',s.replace('u8 k, b;','u32 k : 8; u32 b : 8;')))
  C['00e80cb0'].append((l+'6',s.replace('struct S { u8 k','enum KE { K0, K1 = 14 };\nstruct EB { u8 v; operator KE() const { return (KE)v; } };\nstruct S { EB k')))
  C['00e80cb0'].append((l+'7',s.replace('struct S { u8 k','struct EB { u8 v; operator int() const { return v; } };\nstruct S { EB k').replace('switch ((int)s->k)','switch (s->k)')))
for a in ('00e6cef0','00e6d028'):
  C[a]=[]
  for l,s in OLD[a]:
    if l[1]!='5': continue
    for k,b in (('a','Hk& b = a; Ev e; int n = b.n; for (int i = n - 1; i >= 0; i--) b[i].p->go(&e); b.n = 0;'),('b','Hk& b = a; Ev e; for (int i = b.n - 1; i >= 0; i--) b[i].p->go(&e); b.n = 0;'),('c','fire();')):
      i=s.index('T::~T() {'); j=s.index('\n',i)
      t=s[:i]+'T::~T() { '+b+' }'+s[j:]
      if k=='c': t=t.replace('Hk a; virtual ~T();','Hk a; virtual ~T(); void fire() { fr(a); } static void fr(Hk& b) { Ev e; for (int i = b.n - 1; i >= 0; i--) b[i].p->go(&e); b.n = 0; }')
      C[a].append((l+k,t))
      C[a].append((l+k+'M',t.replace('struct Ev : RO { int z[5]; virtual ~Ev() {} }','struct Ev0 : RO { virtual ~Ev0() {} };\nstruct Ev : Ev0 { int z[5]; }')))
F('00b88598','struct E { int a, b; u8 u; };\nextern E G[];\n','int @(int* o)','for (int i = 0; i < 15; i++) if (!G[i].u) { G[i].a = 0; G[i].b = 0; G[i].u = 1; *o = i; return 0; } return -1;','for (u32 i = 0; i < 15; i++) if (!G[i].u) { G[i].a = 0; G[i].b = 0; G[i].u = 1; *o = i; return 0; } return -1;','for (int i = 0; i < 15; i++) if (!G[i].u) { *o = i; G[i].a = 0; G[i].b = 0; G[i].u = 1; return 0; } return -1;','for (int i = 0; i < 15; i++) if (G[i].u == 0) { E e = {0, 0, 1}; G[i].a = 0; G[i].b = 0; G[i].u = true; *o = i; return 0; } return -1;')
for a in ('00de2530','00de2778'):
  C[a]=[]
  for l,s in OLD[a]:
    for k,rp in (('a',[('(cap & 0x40000000) | o.n','o.n | (cap & 0x40000000)')]),('b',[('(cap & 0x40000000) | o.n','o.n | (cap & 0x40000000)'),('n = o.n; float* x = d; const float* y = o.d; for (int i = 0; i < n; i++) x[i] = y[i];','int k = o.n; float* x = d; n = k; const float* y = o.d; for (int i = 0; i < k; i++) x[i] = y[i];')]),('c',[('(cap & 0x40000000) | o.n','o.n | (cap & 0x40000000)'),('n = o.n; float* x = d; const float* y = o.d; for (int i = 0; i < n; i++) x[i] = y[i];','n = o.n; cp(d, o.d, n);'),('struct Hk {','static inline void cp(float* x, const float* y, int n) { for (int i = 0; i < n; i++) x[i] = y[i]; }\nstruct Hk {')])):
      t=s
      for p,q in rp: t=t.replace(p,q)
      for v,(p,q) in (('0',('','')),('1',('(int k, const Hk& o) :','(int k, const Hk& o_) :'))):
        C[a].append((l+k+v,t.replace('{ a = o; }','{ const Hk& o = o_; a = o; }').replace(p,q) if v=='1' else t))
C['00d36d30']=[]
for l,s in OLD['00d36d30'][:4]:
  C['00d36d30']+=[(l+'a',s.replace('cp(h.d, l.h);','vf* d = h.d; cp(d, l.h);')),(l+'b',s.replace('cp(vf* d, N* p)','cp(vf* const& e, N* p)').replace('{ while','{ vf* d = e; while')),(l+'c',s.replace('h.rs(l.n); cp(h.d, l.h);','h.rs(l.n); l.cp(h.d);').replace('struct Li { N* h;','struct Li { void cp(vf* d) const { N* p = h; vf* o = d; while (p) { *o = p->v; o++; p = p->nx; } } N* h;')),(l+'d',s.replace('h.rs(l.n); cp(h.d, l.h);','h.rs(l.n); int i = 0; for (N* p = l.h; p; p = p->nx) h.d[i++] = p->v;')),(l+'e',s.replace('h.rs(l.n); cp(h.d, l.h);','h.rs(l.n); vf* d = &h.d[0]; vf* o = d; N* p = l.h; while (p) { *o = p->v; o++; p = p->nx; }'))]
if __name__=='__main__':
  for a,it in C.items():
    flags(['-O3'] if a<'00b8b000' else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,1,40)
    except Exception as e: print(a,'EXC',str(e)[:200])
