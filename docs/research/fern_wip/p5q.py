import p5p; from p5p import *
C.clear()
s=open(S+'/hkok/00ca7ad0.cpp').read()
C['00ca7ea8']=[('a',s.replace('_ZN1TD0Ev 00ca7ad0','_ZN1TD1Ev 00ca7ea8'))]
DEF=VV+'struct Cm { u8 ty, k, y, sz; char z[8]; float f; vf v; };\nstruct Bk { int n; char z[12]; char d[4]; };\ntypedef void (*Fn)(void*, void*, void*);\ntypedef void (*Fn2)(void*, void*, float, float, void*);\nstruct En { Fn f; Fn2 g; int z[14]; };\nstruct Tb { char z[5840]; En e[1]; };\n'
HD='int k = 1; Bk** q = *t; for (;;) { Bk* b = *q; char* c = b->d; char* e = (char*)b + (b->n + 16); do { Cm* m = (Cm*)c; switch (m->ty) { %s } } while (c < e); q = &(*t)[k]; k++; }'
def cs(d,fl,oth,z='case 0: c += m->sz; break; case 1: return;'): return 'case 4: case 5: case 12: case 13: { %s %s break; } %s case 2: case 3: case 6: case 10: case 11: case 14: { %s break; }'%(fl,d.replace('@','32'),z,d.replace('@','16'))
d1='char* o = c; int i = m->k; c += m->sz; Fn f = (*x)->e[i].f; if (f) f(m, o + @, x);'
d1b='char* o = c; Fn f = (*x)->e[m->k].f; c += m->sz; if (f) f(m, o + @, x);'
fl='m->f = 1.0f; m->v = (vf){0.0f, 0.0f, 0.0f, 0.0f};'
F('00e7aee8',DEF,'void @(Bk*** t, Tb** x)',*[HD%cs(d,fl,'') for d in (d1,d1b)],*[(HD%cs(d,fl,'')).replace('int k = 1; Bk** q = *t; for (;;) { Bk* b = *q;','for (int k = 0;;) { Bk* b = (*t)[k++];').replace('q = &(*t)[k]; k++; }','}') for d in (d1,)])
d2='char* o = c; int i = m->k; c += m->sz; Fn2 f = (*x)->e[i].g; if (f) f(m, o + @, a, b_, x);'
F('00e7b0b0',DEF,'void @(Bk*** t, float a, float b_, Tb** x)',*[HD%cs(d2,f2,'') for f2 in ('if (m->f == a) m->f = b_; else m->f = 1.0f;',)])
F('00d17860',TL+'struct M { int z[2]; int n; };\nstruct P { int a; void* b; };\nstruct D { void* a; P* p; int n; };\nstruct E { void* a; int y; D* d; int z[3]; };\nextern "C" { void fn_00c90708(u32, void*); int fn_00cb8954(M*, D*); int fn_00cb88d8(M*, D*, int); void fn_00cb92e4(M*, D*, int); }\n#define FR(x) fn_00c90708(tls_00bdd1b0_0.f_0, x)\n','void @(void* z, E* a, int n, M* m)',*[f'for (int i = 0; i < n; i++) {{ E& e = a[i]; D* d = e.d; if (d) {{ if (fn_00cb8954(m, d) <= m->n && fn_00cb88d8(m, d, 0)) {{ P* p = d->p; for (int j = 0; j < d->n; j++) FR(p[j].b); FR(p); FR(d->a); FR(d); fn_00cb92e4(m, {x}, 0); FR(e.a); }} }} }} FR(a);' for x in ('d','e.d')])
F('00f5dce0','extern "C" void fn_010572f4(void*, int);\nstruct Hk { char* d; int n; int cap; void push(char x) { if (n == (cap & 0x3fffffff)) fn_010572f4(this, 1); d[n++] = x; } };\n','void @(float f, Hk* a)','for (int i = 0; i < 4; i++) a->push(0); *(float*)(a->d + a->n - 4) = f;','a->push(0); a->push(0); a->push(0); a->push(0); *(float*)&a->d[a->n - 4] = f;')
F('00d522b0',TL+RR+VV+'extern "C" void fn_00c86700(void*, int, int);\nstruct V4 { float x, y, z, w; };\ntemplate <class T> struct Hk { T* d; int n; int cap; Hk() : d(0), n(0), cap(0x80000000) {} T& operator[](int i) { return d[i]; } T* b() { return n ? d : 0; } void ss(int m) { int c = cap & 0x3fffffff; if (c < m) { int c2 = c * 2; fn_00c86700(this, m < c2 ? c2 : m, sizeof(T)); } n = m; } ~Hk() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T), 24); } };\nstruct Sv { char* d; int n, st; };\nstruct Cf { int a, b, c; u16 d; };\nstruct T { int z[2]; Cf* c; };\nextern "C" int fn_00d45638(Cf*, const void*, int, int, int);\nstatic inline vf mk(float x, float y, float z) { union { float f[4]; vf v; } u; u.f[0] = x; u.f[1] = y; u.f[2] = z; u.f[3] = 0; return u.v; }\n','int @(T* t, Sv* s, Cf* c)',*[f'if (s->st == 16) {{ *t->c = *c; return fn_00d45638(t->c, s->d, s->n, 0, 0); }} Hk<vf> v; char* p = s->d; v.ss(s->n); for (int i = 0; i < s->n; i++) {{ float* f = (float*)p; v[i] = {m}; p += s->st; }} {b} *t->c = *c; return fn_00d45638(t->c, q, v.n, 0, 0);' for m in ('mk(f[0], f[1], f[2])',) for b in ('vf* q = v.b();','vf* q = 0; if (v.n) q = v.d;')])
if __name__=='__main__':
  for a,it in C.items():
    if not it: print(a,'none'); continue
    flags(['-O3'] if a<'00b8b000' else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,2,60)
    except Exception as e: print(a,'EXC',str(e)[:200])
