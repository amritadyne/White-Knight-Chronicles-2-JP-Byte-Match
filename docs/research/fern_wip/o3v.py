import o3u; from o3u import *
OLD=dict(C); C.clear()
for a in ('00ca6ec0','00ca6fe0'):
  s=OLD[a][0][1]
  C[a]=[('a',s.replace('void all() { for','void all() { Hk<void*>& a = this->a; for')),('b',s.replace('P::~P() { all(); }','P::~P() { Hk<void*>& b = a; for (int i = 0; i < b.n; i++) fn_00c8f930(tls_00bdd1b0_0.f_0, b[i], size, 1); b.clr(); cur = size; }'))]
C['00fd6038']=[(l,s.replace('__dcbt(o + 4);','__asm__ volatile ("dcbt 0,%0" : : "r"(o + 4));')) for l,s in OLD['00fd6038']]+[(l+'p',s.replace('__dcbt(o + 4);','__builtin_prefetch(o + 4);')) for l,s in OLD['00fd6038']]
W2=VV+'struct M { vf v[8]; };\nstruct Y { vf a, b; };\nstruct W0 { vf v[14]; const vf& tr() const { return v[13]; } };\nstruct X { int z[40]; u32 off; int y[15]; W0 w; W0 q; W0& ww() { return w; } };\nstruct T { int z[3]; char* m; int y[2]; Y* p; };\nextern "C" void fn_00c8dff4(vf*, vf*, void*);\nstatic inline vf ld(const W0* w) { return w->v[13]; }\n'
F('00edeea8',W2,'void @(T* t, Ar<X*>* a)',*[f'for (int i = 0; i < a->n; i++) {{ X* x = (*a)[i]; vf* m = (vf*)(t->m + x->off); {p} vf s = m[5]; m[5] = t->p[x->off / 128].b; {c} m[5] = s; }}' for p in ('m[1] = x->ww().tr();','m[1] = ld(&x->w);','W0* w = &x->w; m[1] = w->v[13];') for c in ('fn_00c8dff4(m + 2, m + 5, &x->q);',)])
F('00d8dc10',o3u.VV+'struct Hk { vf* d; int n; u32 cap; };\nstruct M { float f[12]; };\nstruct T { int z[16]; M* d; int y[2]; int n; };\nextern "C" void fn_00c86700(Hk*, int, int);\n','void @(T* t, Hk* o)',*[f'int n = t->n; int c = o->cap & 0x3fffffff; if (c < n) {{ int m = c * 2; fn_00c86700(o, n < m ? m : n, 16); }} o->n = n; for (int i = 0; i < t->n; i++) {{ {b} }}' for b in ('float* p = &t->d[i / 4].f[i & 3]; float a = p[0], b = p[4], c = p[8]; union { vf v; float f[4]; int w[4]; } u; u.f[0] = a; u.f[1] = b; u.f[2] = c; u.w[3] = 0; o->d[i] = u.v;','float* p = &t->d[i / 4].f[i & 3]; float a = p[0], b = p[4], c = p[8]; vf v = {a, b, c, 0.0f}; o->d[i] = v;','float* p = &t->d[i / 4].f[i & 3]; float c = p[8], b = p[4], a = p[0]; vf v = {a, b, c, 0.0f}; o->d[i] = v;','float* p = &t->d[i / 4].f[i & 3]; float a = p[0], b = p[4], c = p[8]; union { vf v; float f[4]; int w[4]; } u; u.f[2] = c; u.f[0] = a; u.f[1] = b; u.w[3] = 0; o->d[i] = u.v;')])
F('00edead0',VV+'struct Z5 { u64 x, y; int s[5]; };\nstruct Z8 { u64 x, y; int s[8]; };\nstruct ZZ { u64 x, y; int s[8]; ZZ& operator=(const ZZ& o) { x = o.x; y = o.y; for (int i = 0; i < 5; i++) s[i] = o.s[i]; s[5] = o.s[5]; s[6] = o.s[6]; s[7] = o.s[7]; return *this; } };\nstruct E { float a, b; u8 c; int d, e, f; int pp[2]; vf v, w; ZTY z; E& operator=(const E& o) { a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; f = o.f; v = o.v; w = o.w; z = o.z; return *this; } };\nstruct T { int z[12]; Ar<E> a; };\nstruct Q { int z[2]; int k; };\n','void @(T* t, Q* q)','Ar<E>& a = t->a; for (int i = a.n - 1; i >= 0; i--) { if (a[i].f == q->k) { a.n--; a[i] = a[a.n]; } }','Ar<E>& a = t->a; int n = a.n; for (int i = n - 1; i >= 0; i--) { E& e = a[i]; if (e.f == q->k) { a.n--; e = a[a.n]; } }')
C['00edead0']=[(l+k,s.replace('ZTY',k)) for l,s in C['00edead0'] for k in ('Z8','ZZ')]
B=[]
for li,ri in (('i + 1 - j','i + j'),('i - (j - 1)','i + j'),('i - j + 1','i + j')):
  B.append(f'float L[4], R[4]; N[0] = 1.0f; for (int j = 1; j <= p; j++) {{ L[j] = u - (*U)[{li}]; R[j] = (*U)[{ri}] - u; float s = 0.0f; for (int r = 0; r < j; r++) {{ float t = N[r] / (R[r + 1] + L[j - r]); N[r] = s + R[r + 1] * t; s = L[j - r] * t; }} N[j] = s; }}')
  B.append(B[-1].replace('int j = 1; j <= p; j++','int j = 1; j < p + 1; j++'))
B.append('float L[4], R[4]; N[0] = 1.0f; for (int j = 0; j < p; j++) { L[j + 1] = u - (*U)[i - j]; R[j + 1] = (*U)[i + 1 + j] - u; float s = 0.0f; for (int r = 0; r <= j; r++) { float t = N[r] / (R[r + 1] + L[j + 1 - r]); N[r] = s + R[r + 1] * t; s = L[j + 1 - r] * t; } N[j + 1] = s; }')
B.append('float L[4], R[4]; N[0] = 1.0f; int l = i; int k = i + 1; for (int j = 1; j <= p; j++) { L[j] = u - (*U)[l--]; R[j] = (*U)[k++] - u; float s = 0.0f; for (int r = 0; r < j; r++) { float t = N[r] / (R[r + 1] + L[j - r]); N[r] = s + R[r + 1] * t; s = L[j - r] * t; } N[j] = s; }')
F('00f9c950','','void @(int i, float u, int p, float** U, float* N)',*B)
for a in ('00b07488','00b07cb4'):
  s=[s for l,s in OLD[a] if l=='0d'][0]
  C[a]=[(k,s.replace('stub_0105af08(int*, int)','stub_0105af08(int*, %s)'%k)) for k in ('u32','u64','s64','void*','bool')]
  C[a]+=[('l1',s.replace('t->go = false; stub_0105b268(t->c2);','stub_0105b268((t->go = false, t->c2));'))]
  C[a]+=[('ty'+k,s.replace('u64 p','%s p'%k)) for k in ('s64',)]
  if a=='00b07488': C[a]+=[('f'+k,s.replace('void (*f)(u64)','%s (*f)(%s)'%q)) for k,q in (('i',('int','u64')),('v',('u32','s64')))]
for a in ('00ddd890','00ddd9c8'):
  C[a]=[(l,s.replace('virtual void v3(); ',''.join(f'virtual void v{i}(); ' for i in range(3,15))).replace('e.b16 == 1) e.v12 = x->a20; else e.v12 = x->a32;','e.b16 != 1) e.v12 = x->a32; else e.v12 = x->a20;').replace('e.b17 == 1) e.v32 = x->a44; else e.v32 = x->a68;','e.b17 != 1) e.v32 = x->a68; else e.v32 = x->a44;').replace('e.b16 == 1 ? x->a20 : x->a32','e.b16 != 1 ? x->a32 : x->a20').replace('e.b17 == 1 ? x->a44 : x->a68','e.b17 != 1 ? x->a68 : x->a44')) for l,s in OLD[a]]
if __name__=='__main__':
  for a,it in C.items():
    flags(['-O3'] if a<'00b8b000' else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,1,26)
    except Exception as e: print(a,'EXC',str(e)[:200])
