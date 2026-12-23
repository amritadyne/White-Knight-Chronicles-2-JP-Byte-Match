import p6e; from p6e import *
PA=dict(C); C.clear()
s=PA['00d75d60'][1][1].replace('if (i & 1) { *d++ = s[i] + b; *d++ = s[i - 1] + b; } else { *d++ = s[i - 1] + b; *d++ = s[i] + b; }','if ((i & 1) == 0) { *d++ = s[i - 1] + b; *d++ = s[i] + b; } else { *d++ = s[i] + b; *d++ = s[i - 1] + b; }')
C['00d75d60']=[]
for l,t in (('a',s),('b',s.replace('*d++ = s[i - 1] + b; *d++ = s[i] + b; } else','*d++ = b + s[i - 1]; *d++ = b + s[i]; } else')),('c',s.replace('s[i - 1] + b','b + s[i - 1]')),('d',s.replace('s[i] + b; *d++ = s[i - 1]','b + s[i]; *d++ = s[i - 1]')),('e',PA['00d75d60'][1][1])):
  C['00d75d60']+=[(l,t),(l+'i',t.replace('fn_00bc8580(void*, const void*, u32)','fn_00bc8580(void*, const void*, int)'))]
s=PA['00e03ef8'][1][1]
C['00e03ef8']=[]
for k,x in enumerate(('int ix(const T& x) { int i; for (i = n - 1; i >= 0; i--) if (d[i] == x) return i; return -1; }','int ix(T x) const { for (int i = n - 1; i >= 0; i--) { if (d[i] == x) return i; } return -1; }','int ix(T x) const { int i = n; while (--i >= 0) if (d[i] == x) return i; return -1; }')):
  for j,r in enumerate(('void rm(int i) { n--; d[i] = d[n]; }','void rm(int i) { d[i] = d[--n]; }','void rm(int i) { T* q = d + i; n--; *q = d[n]; }')):
    t=s.replace('int ix(const T& x) { for (int i = n - 1; i >= 0; i--) if (d[i] == x) return i; return -1; }',x).replace('void rm(int i) { n--; d[i] = d[n]; }',r)
    C['00e03ef8']+=[(f'{k}{j}',t),(f'{k}{j}d',t.replace('int i = a.ix(c); if (i >= 0) {','for (int i = a.n - 1; i >= 0; i--) if (a[i] == c) {').replace('w->d = 1; } else { fire(w, c, false); }','w->d = 1; return; } fire(w, c, false);'))]
# quicksort e2df98
Q='''struct Bd { char z[20]; int p; };
struct Lk { int z; char c; s8 o; Bd* b() { return (Bd*)((char*)this + o); } };
struct En { Lk* a; Lk* b; };
extern "C" { static __attribute__((noinline)) bool stub_00e2b5c8(const En& a, const En& b) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(&a), "r"(&b)); return r; }
static __attribute__((noinline)) void stub_00e2de28(En* p, int l, int r, u8 x) { __asm__ volatile ("" : : "r"(p), "r"(l), "r"(r), "r"(x) : "memory"); } }
template <class T> struct Hk { T* d; int n; int cap; };
static inline void qs(En* p, int d, int h) { for (;;) { int i = h; int j = d; En s = p[(d + h) >> 1]; do { while (stub_00e2b5c8(p[j], s)) j++; while (stub_00e2b5c8(s, p[i])) i--; if (j <= i) { if (j != i) { En x = p[i]; p[i] = p[j]; p[j] = x; } i--; j++; } } while (j <= i); if (d < i) stub_00e2de28(p, d, i, 0); if (j < h) { d = j; } else break; } }
'''
C['00e2df98']=[('a',W+Q+'extern "C" void fn_00e2df98(Hk<En>* t) { En* b = t->d; En* e = b + t->n; for (En* q = b; q < e; q++) { if (q->b->b()->p > q->a->b()->p) { Lk* x = q->a; q->a = q->b; q->b = x; } } if (t->n > 1) qs(t->d, 0, t->n - 1); }\n// as .fn_00e2df98 00e2df98\n'),
('b',W+Q+'extern "C" void fn_00e2df98(Hk<En>* t) { En* q = t->d; En* e = q + t->n; for (; q < e; q++) { Lk* a = q->a; Lk* b = q->b; if (b->b()->p < a->b()->p) { q->a = b; q->b = a; } } if (t->n > 1) qs(t->d, 0, t->n - 1); }\n// as .fn_00e2df98 00e2df98\n')]
PL=TL+hp+'''struct ND { ND* nx; };
'''
F('00de5b18',VV+'struct Aabb { vf a, b; void inc(const Aabb& o) { a = vec_min(a, o.a); b = vec_max(b, o.b); } };\nstruct M4 { vf c[4]; };\nstruct Sh { '+vt(8,'void ab(const M4&, float, Aabb&)')+' };\nstruct T { int z[4]; float r; int y[3]; vf he, ce; u8 on; Sh** d; int n; };\nextern const vf mk;\n#define Z ((vf){0,0,0,0})\n#define VA(x) vec_and(x, *(const vf*)&mk)\n','void @(T* t, const M4& m, float tol, Aabb* o)',*[
 'if (t->on) { union { float f[4]; vf v; } u; u.f[0] = tol + t->r; vf h = t->he; vf x = VA(vec_madd(vec_splat(h, 0), m.c[0], Z)); vf y = VA(vec_madd(vec_splat(h, 1), m.c[1], Z)); vf z = VA(vec_madd(vec_splat(h, 2), m.c[2], Z)); vf e = vec_add(vec_add(x, y), vec_add(z, vec_splat(u.v, 0))); vf c = t->ce; vf q = vec_madd(vec_splat(c, 2), m.c[2], vec_madd(vec_splat(c, 1), m.c[1], vec_madd(vec_splat(c, 0), m.c[0], m.c[3]))); o->b = vec_add(e, q); o->a = vec_add(vec_sub(Z, e), q); return; } Hk<Sh*>& a = t->a; a[0]->ab(m, tol, *o); for (int i = 1; i < a.n; i++) { Aabb u; a[i]->ab(m, tol, u); o->inc(u); }'])
C['00de5b18']=[(l,t.replace('Sh** d; int n; };','Hk<Sh*> a; };').replace('struct Aabb {','template <class T> struct Hk { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };\nstruct Aabb {')) for l,t in C['00de5b18']]
if __name__=='__main__':
  for a,it in C.items():
    if not it: continue
    flags(['-O3'] if a<'00b8b000' or a in O3E else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,3,60)
    except Exception as e: print(a,'EXC',str(e)[:200])
