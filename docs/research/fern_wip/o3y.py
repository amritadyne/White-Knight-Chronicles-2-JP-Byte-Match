import o3x; from o3x import *
OLD=dict(C); C.clear()
for a in ('00ca6ac0','00ca69a0'):
  C[a]=[]
  for l,s in OLD[a]:
    if l[0]=='n' or l[-1]!='0': continue
    C[a].append((l+'N',s.replace('struct M : B { virtual ~M() {} };','struct M0 : B { virtual ~M0() {} };\nstruct M : M0 { virtual ~M() {} };')))
    C[a].append((l+'V',s.replace('virtual ~B() {}','virtual ~B() {} virtual void q();')))
    C[a].append((l+'I',s.replace('virtual ~M() {} };','virtual ~M() {} };').replace('struct T : M {','struct T : public M {').replace('virtual ~M() {}','')))
F('00f771f0','struct P { int z[4]; int n; };\nstruct HB { u8 b; HB(bool x) : b(x) {} HB(const HB& o) : b(o.b) {} };\nstruct T { P* p; int z[6]; Ar<int> a; u8 b0, b1; };\n','HB @(const T& t)',*[f'{p}; for (int i = 0; i < n; i++) if ((t.a[i] & 1) && (t.a[i] & 2)) return {r}; if (t.b1) for (int i = 0; i < n; i++) if (t.a[i] & 1) return {r}; if (t.b0) for (int i = 0; i < n; i++) if (t.a[i] & 2) return {r}; return {q};' for p in ('int n = t.p->n','const int n = t.p->n') for r,q in (('HB(false)','HB(true)'),)])
s=C['00f771f0'][0][1]
C['00f771f0']+=[('v',s.replace('HB fn_00f771f0(const T& t)','void fn_00f771f0(HB* o, const T& t)').replace('return HB(false)','{ o->b = false; return; }').replace('return HB(true)','o->b = true')),('w',s.replace('HB fn_00f771f0(const T& t)','void fn_00f771f0(HB& o, const T& t)').replace('return HB(false)','{ o = HB(false); return; }').replace('return HB(true)','o = HB(true)')),('u',s.replace('HB fn_00f771f0(const T& t)','void fn_00f771f0(u32 o, const T& t)').replace('return HB(false)','{ *(u8*)o = false; return; }').replace('return HB(true)','*(u8*)o = true'))]
F('00b21564','struct E { void* a; u32 id; int z[3]; };\nstruct T { int z[4]; Ar2<E> a; };\nextern "C" __attribute__((noinline)) int stub_00bc97a0(u32, const char*);\nstruct R { int i; R(int x) : i(x) {} R(const R& o) : i(o.i) {} };\n'.replace('Ar2<E>','struct { int c; int n; E* d; }'),'int* @(int* o, T* t, const char* s)','int n = t->a.n; for (int i = 0; i < n; i++) { u32 id = t->a.d[i].id; if (s == 0) { if (id == 0) { *o = i; return o; } } else if (id && stub_00bc97a0(id, s)) { *o = i; return o; } } *o = 0; return o;','int n = t->a.n; for (int i = 0; i < n; i++) { u32 id = t->a.d[i].id; if ((s && id) ? stub_00bc97a0(id, s) != 0 : (s == 0 && id == 0)) { *o = i; return o; } } *o = 0; return o;','int n = t->a.n; E* d = t->a.d; for (int i = 0; i < n; i++) { if (s == 0) { if (d[i].id == 0) { *o = i; return o; } } else if (d[i].id == 0 || stub_00bc97a0(d[i].id, s)) { *o = i; return o; } } *o = 0; return o;','int n = t->a.n; E* d = t->a.d; if (n) { if (s) { for (int i = 0; i < n; i++) if (d[i].id == 0 || stub_00bc97a0(d[i].id, s)) { *o = i; return o; } } else for (int i = 0; i < n; i++) if (d[i].id == 0) { *o = i; return o; } } *o = 0; return o;')
F('00b425cc','struct E { u8 a, b, c, d; };\nstruct H { u16 n; u8 z; u8 k; E e[1]; };\nstruct St { H* h; int y; u32* p; };\nstruct Q { int z[3]; u32 fl; };\nstruct T { int z[20]; int m[256]; };\nstruct U { int a[128]; int b[16]; int z[4]; int c[1]; };\n'.replace('struct T { int z[20]; int m[256]; };\n','struct T { int z[20]; int y[128]; int a[16]; int b[16]; };\n'),'void @(T* t, Q* q, St* s)','H* h = s->h; u32 fl = q->fl; for (u32 i = 0; i < h->n; i++) { u32 k = h->k << 8; }')
del C['00b425cc']
F('00fe5430',VV+'struct N { int y; int id; int w; N* nx; };\nstruct E { vf p; vf d; N* h0; N* h1; N* t0; int i1; };\nstruct E2 { vf p; float d[3]; float ds; N* h0; N* h1; };\nstruct Ee { vf p; float d[3]; float ds; int h0; int i0; int h1; int i1; };\nstruct T { int y; float best; int z[2]; Ee* a; int w[7]; int en; int v[3]; int n; int cap; };\n'.replace('int n; int cap; };','int n; };'),'void @(E2* s, T* t)','')
del C['00fe5430']
F('00df2d68','struct B { int z[9]; u32 f; };\nstruct Fi { u8 a, l; u8 z[7]; u8 k; u16 x : 2; u16 lo : 14; };\nstruct T { int z[50]; B* b; };\n','void @(T* t)','')
del C['00df2d68']
if __name__=='__main__':
  for a,it in C.items():
    flags(['-O3'] if a<'00b8b000' else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,1,40)
    except Exception as e: print(a,'EXC',str(e)[:200])
