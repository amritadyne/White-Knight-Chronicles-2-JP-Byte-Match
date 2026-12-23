import p5t; from p5t import *
PT=dict(C); C.clear()
O3E={'00c5fbc8','00c7ae30','00c81a78','00c7abf8','00c81840'}
OD='extern "C" void fn_00b2dfdc(void*, u32);\n'
for a in ('00c7abf8','00c81840'):
  s=PT['00c7ae30'][0][1].replace('00c7ae30',a).replace('D1Ev','D0Ev').replace('struct T : M { virtual ~T(); };',OD+'struct T : M { virtual ~T(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 36); } };')
  C[a]=[('a',s),('b',s.replace('fn_00b2dfdc(p, 36)','fn_00b2dfdc(p, n)'))]
s=PT['00ef7218'][1][1].replace('00ef7218','00ef7a40').replace('D1Ev','D0Ev')
s=s.replace('u16 size; s16 refs; };','u16 size; s16 refs; void operator delete(void* p) { fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((RO*)p)->size, 52); } };')
C['00ef7a40']=[('a',s)]
# dd0268: composite agent
F('00dd0268',TL+'struct Cd { void* s; int k; void* t; Cd* p; };\nstruct Sh { '+vt(6,'void* mk(const Cd*, const Cd*, void*)')+' int ty; };\nstruct RO { u16 size; s16 refs; RO() : refs(1) {} virtual ~RO(); };\nstruct AG : RO { };\n'
 'static inline const Cd* rt(const Cd* c) { while (((const Cd*)c)->p) c = c->p; return c; }\n','void* @(Cd* a, Cd* b, void* c, void* d)','return 0;')
C['00dd0268']=[]
F('00ddbfe8',hp+'struct V4s { int k, h; };\nstruct Bv { '+vt(6,'void* get(int, char*)')+' };\nstruct Cdb { void* s; int k; void* t; const Cdb* p; };\nstruct bR { u8 b; bR(); };\nstruct Bl { u8 b; operator u8() const { return b; } };\nstruct Fl { virtual Bl ok(const void*, const void*, const void*, int); };\nstruct Sp { '+vt(10,'void go(const void*, const void*, void*)')+' };\nstruct hC { char* b; int* k; int n; };\nstruct Sh { int z[4]; Bv v; int y[3]; char* c; int* k; int n; };\nstruct Bd { int z[9]; Fl* f; };\nstruct Cc { int a, b, t; };\n','void @(Sh* t, const Bd* b, const Cc* c, void* o)','return;')
C['00ddbfe8']=[]
F('00d34bb8',TL+VV+'extern "C" void fn_00c86700(void*, int, int);\nstruct V4 { vf q; } ;\ntemplate <class T> struct Hk { T* d; int n; int cap; T* ex(int k) { int o = n; int m = o + k; int c = cap & 0x3fffffff; if (m > c) { int c2 = c * 2; fn_00c86700(this, m < c2 ? c2 : m, sizeof(T)); } n = m; return d + o; } };\nstruct Nd { Nd* nx; int y[3]; vf v; int a, b, c; };\nstruct Lt { Nd* h; int n; };\nstruct M { char z[208]; vf t; char y[16]; vf s; };\nstruct T { int z[2]; M* m; };\n','void @(T* t, int w, Hk<V4>* o)',*[
 'if (w) { M* m = t->m; Lt* l = (Lt*)((char*)m + 20); V4* p = o->ex(l->n); for (Nd* n = l->h; n; n = n->nx) { union { float f[4]; vf v; } u; u.f[0] = (float)n->a; u.f[1] = (float)n->b; u.f[2] = (float)n->c; u.f[3] = 0; vf r = VX; p->q = r; p++; } } else { Lt* l = (Lt*)((char*)t->m + 20); V4* p = o->ex(l->n); for (Nd* n = l->h; n; n = n->nx) { p->q = n->v; p++; } }'.replace('VX',x) for x in ('vec_add(vec_madd(u.v, m->s, VF4()), m->t)',)])
F('00d95c70','extern "C" void fn_00c86700(void*, int, int);\ntemplate <class T> struct Hk { T* d; int n; int cap; T& operator[](int i) { return d[i]; } void rs(int m) { int c = cap & 0x3fffffff; if (c < m) fn_00c86700(this, m, sizeof(T)); } void ss(int m) { rs(m); int c = cap & 0x3fffffff; if (c < m) { int c2 = c * 2; fn_00c86700(this, m < c2 ? c2 : m, sizeof(T)); } n = m; } };\nstruct P { int z[7]; int n; int y[5]; int o; };\nstruct T { int z[5]; u8 b; int y[6]; int bits; Hk<P> p; Hk<u16> k; u8 m; };\nextern "C" void fn_00da39f8(u32, void*, u8, u16*);\n'.replace('int y[6]; int bits;','int y[6]; int bits;'),'void @(T* t, void* s, u8 m)',*[
 'int o = 0; for (int i = 0; i < t->p.n; i++) { t->p[i].o = o; o += t->p[i].n; } t->k.ss(o); u8 f = '+x+'; int j = 0; for (int i = 0; i < t->p.n; i++) for (int q = 0; q < t->p[i].n; q++) { fn_00da39f8((i << (32 - t->bits)) | q, s, f, &t->k[j++]); } t->m = m; t->b = 1;' for x in ('m == 5','m != 5')])
F('00cca938',TL+HK1+'#undef X\nstruct Fl { void* h; int n; };\nstruct TM { char z[36]; int lim; char y[40]; Fl f[8]; };\nextern "C" { void fn_00c8e590(TM*, void*, int, int); void fn_00cca510(void*); }\nstatic inline void rel(void* p) { TM* m = (TM*)tls_00bdd1b0_0.f_0; if (m->f[0].n < m->lim) { Fl* q = &m->f[0]; *(void**)p = q->h; q->n++; q->h = p; } else fn_00c8e590(m, p, 5, 28); }\nstruct K { ~K() { fn_00cca510(this); } void operator delete(void* p) { rel(p); } };\nstruct G { int z[12]; Hk<K*> a; ~G() { for (int i = 0; i < a.n; i++) delete a[i]; a.n = 0; } void operator delete(void* p) { rel(p); } };\nstruct T { int z[12]; Hk<G*> a; ~T(); };\n'.replace('#undef X\n',''),'void @x(T* t)','return;')
s=C['00cca938'][0][1]; i=s.index('extern "C" void fn_00cca938')
C['00cca938']=[('a',s[:i]+'T::~T() { for (int i = 0; i < a.n; i++) delete a[i]; a.n = 0; }\n// as ._ZN1TD1Ev 00cca938\n')]
F('00b0f168','struct S; typedef S& (*M)(S&);\nstruct O; \nextern "C" { S& fn_00c61740(S&, const char*); S& fn_00c6b7a8(S&); S& fn_00c6c998(S&, int); void fn_00b0ea00(void*, int); extern S cout_; extern const char s1[], s2[], s3[], s4[], s5[]; }\nstatic inline void ind(int n) { if (n <= 64) for (int i = 0; i < n; i++) fn_00c61740(cout_, s2); }\nstruct T { int z[3]; const char* nm; int v; int q; int n; void** d; };\n','void @(T* t, int n)','ind(n); fn_00c6b7a8(fn_00c61740(fn_00c61740(cout_, s1), t->nm)); ind(n); fn_00c6b7a8(fn_00c61740(cout_, s3)); ind(n + 1); fn_00c6b7a8(fn_00c6c998(fn_00c61740(cout_, s4), t->v)); int k = t->n; for (int i = 0; i < k; i++) fn_00b0ea00(t->d[i], n + 1); ind(n); fn_00c6b7a8(fn_00c61740(cout_, s5));','ind(n); fn_00c6b7a8(fn_00c61740(fn_00c61740(cout_, s1), t->nm)); ind(n); fn_00c6b7a8(fn_00c61740(cout_, s3)); n++; ind(n); fn_00c6b7a8(fn_00c6c998(fn_00c61740(cout_, s4), t->v)); int k = t->n; for (int i = 0; i < k; i++) fn_00b0ea00(t->d[i], n); n--; ind(n); fn_00c6b7a8(fn_00c61740(cout_, s5));')
if __name__=='__main__':
  for a,it in C.items():
    if not it: continue
    flags(['-O3'] if a<'00b8b000' or a in O3E else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,2,60)
    except Exception as e: print(a,'EXC',str(e)[:200])
