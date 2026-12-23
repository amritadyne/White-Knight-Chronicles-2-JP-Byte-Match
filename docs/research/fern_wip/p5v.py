import p5u; from p5u import *
PU=dict(C); C.clear()
s=PU['00d95c70'][0][1]; i=s.index('{ int o = 0;')
C['00d95c70']=[(str(k),s[:i].replace('u8, u16*','%s, u16*'%ty)+'{ Hk<P>& p = t->p; int o = 0; for (int i = 0; i < p.n; i++) { p[i].o = o; o += p[i].n; } Hk<u16>& k = t->k; k.ss(o); %s f = m != 5; int j = 0; for (int i = 0; i < p.n; i++) for (int q = 0; q < p[i].n; q++) { fn_00da39f8((i << (32 - t->bits)) | q, s, f, &k[j++]); } t->m = m; t->b = 1; }\n// as .fn_00d95c70 00d95c70\n'%ty) for k,ty in enumerate(('u8','bool','u32'))]
s=PU['00cca938'][0][1]
PUT='struct Fl { void* h; int n; void put(void* p) { %s } };'
s=s.replace('struct Fl { void* h; int n; };',PUT).replace('*(void**)p = q->h; q->n++; q->h = p;','q->put(p);')
s=s.replace('for (int i = 0; i < a.n; i++) delete a[i]; a.n = 0;','Hk<K*>& b = a; for (int i = 0; i < b.n; i++) delete b[i]; b.n = 0;',1).replace('T::~T() { for (int i = 0; i < a.n; i++) delete a[i]; a.n = 0;','T::~T() { Hk<G*>& b = a; for (int i = 0; i < b.n; i++) delete b[i]; b.n = 0;')
C['00cca938']=[(str(k),s.replace('%s',x)) for k,x in enumerate(('*(void**)p = h; n++; h = p;','void* o = h; n++; *(void**)p = o; h = p;','n++; *(void**)p = h; h = p;'))]
s=PU['00b0f168'][1][1].replace('S&, int); void','S&, u32); void').replace('int q; int n; void** d; };','struct { int c; int n; void** d; } a; };')
C['00b0f168']=[('a',s.replace('t->n','t->a.n').replace('t->d[i]','t->a.d[i]')),('b',s.replace('int k = t->n;','A& a = t->a; int k = a.n;').replace('t->d[i]','a.d[i]').replace('struct T {','struct A { int c; int n; void** d; };\nstruct T {').replace('struct { int c; int n; void** d; } a','A a'))]
C['00b0f168']+=[(l+'2',t.replace('n++; ind(n);','int m = n + 1; ind(m);').replace('a.d[i], n)','a.d[i], m)').replace('n--; ind(n)','ind(m - 1)')) for l,t in C['00b0f168']]
F('00d34bb8',TL+VV+'extern "C" void fn_00c86700(void*, int, int);\nstruct V4 { vf q; } ;\ntemplate <class T> struct Hk { T* d; int n; int cap; T* ex(int k) { int o = n; int m = o + k; int c = cap & 0x3fffffff; if (m > c) { int c2 = c * 2; fn_00c86700(this, m < c2 ? c2 : m, sizeof(T)); } n = m; return d + o; } };\nstruct Nd { Nd* nx; int y[3]; vf v; int a, b, c; };\nstruct Lt { Nd* h; int n; };\nstruct M { char z[208]; vf t; char y[16]; vf s; };\nstruct T { int z[2]; M* m; };\n','void @(T* t, int w, Hk<V4>* o)',*[
 'if (w == 0) { Lt& l = *(Lt*)((char*)t->m + 20); V4* p = o->ex(l.n); for (Nd* n = l.h; n; n = n->nx) { p->q = n->v; p++; } } else { M* m = t->m; Lt& l = *(Lt*)((char*)m + 20); V4* p = o->ex(l.n); for (Nd* n = l.h; n; n = n->nx) { union { float f[4]; vf v; } u; u.f[0] = (float)n->a; u.f[1] = (float)n->b; u.f[2] = (float)n->c; u.f[3] = 0; vf r = VX; p->q = r; p++; } }'.replace('VX',x) for x in ('vec_add(vec_madd(u.v, m->s, (vf){0,0,0,0}), m->t)','vec_add(vec_madd(u.v, m->s, (vf)vec_splat_s32(0)), m->t)')])
if __name__=='__main__':
  for a,it in C.items():
    flags(['-O3'] if a<'00b8b000' or a in O3E else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,2,60)
    except Exception as e: print(a,'EXC',str(e)[:200])
