import o3e; from o3e import *
C.clear()
def vt(n,last): return ''.join(f'virtual void v{i}(); ' for i in range(n))+'virtual '+last+'; '
I2='struct I { int z[3]; int id; int y[9]; u32 s; };\nstruct M { int z[5]; int n; I** a; };\n'
for a,id_,lim in (('00b238c8',10,2),('00b239f8',1,3)):
  b=[]
  for l1 in ('u32 i = 0; i < n; i++','int i = 0; i < n; i++'):
    for q in ('t->m[i]','*q++'):
      for ct in ('t->c[s]++;','int* c = t->c; c[s]++;','C& c = *(C*)t->c; c.v[s]++;','++*(t->c + s);'):
        n='int' if 'int i' in l1[:5] else 'u32'
        b.append(f'{n} n = t->n; '+('M** q = t->m; ' if 'q' in q else '')+f'for ({l1}) {{ M* m = {q}; u32 k = m->n; for (u32 j = 0; j < k; j++) {{ I* x = m->a[j]; if (x->id == {id_}) {{ u32 s = x->s; if (s <= {lim}) {{ {ct} }} }} }} }}')
  F(a,I2+'struct C { int v[8]; };\nstruct T { int z[7]; int n; M** m; int y; int c[8]; };\n','void @(T* t)',*b)
F('00d16210','struct A { int a, b; };\nstruct B4 { int a, b, c, d; };\nstruct T { Ar<A> a; Ar<B4> b; };\nstatic inline void f1(char* p, Ar<A>& a) { for (int i = 0; i < a.n; i++) *(char**)(p + a[i].a) = p + a[i].b; }\nstatic inline void f2(char* p, Ar<B4>& a) { for (int i = 0; i < a.n; i++) *(int*)(p + a[i].a) = a[i].b; }\n','void @(T* t, char* p)','Ar<A>& a = t->a; Ar<B4>& b = t->b; f1(p, a); f2(p, b);','f1(p, t->a); f2(p, t->b);','T* u = t; f1(p, u->a); f2(p, u->b);')
F('00da4f20','struct X;\nstruct V { '+vt(11,'void go(float, float, X*)')+'};\nstruct E { int a, b; V* v; };\nstruct T { int z[3]; Ar<E> a; };\n','void @(T* t, float a, float b, X* x)','Ar<E>& s = t->a; E* p = s.d; E* e = p + s.n; while (p != e) { V* v = p->v; p++; if (v) v->go(a, b, x); }','Ar<E>& s = t->a; for (E* p = s.d, *e = s.d + s.n; p != e; p++) if (p->v) p->v->go(a, b, x);')
P='struct E { u8 z[2]; u8 k0; u8 k; };\nstruct P { u8 a, b, c, d; };\nstruct E8 { u8 q[8]; };\nstruct T { int z[20]; int base; int y; E8 e[2]; int n; };\n'
F('00caa658',P,'int @(T* t, u8* p)',*[f'{pre}for (int i = 0; i < t->n; i++) {{ {b} }} {post}' for pre in ('','u8 k = p[1]; ') for b in ('if (t->e[i].q[3] == p[1] && p[0] == t->e[i].q[4]) return t->e[i].q[5];','E8* e = &t->e[i]; if (e->q[3] == p[1]) { if (p[0] == e->q[4]) return e->q[5]; }','E8& e = t->e[i]; if (e.q[3] == p[1] && e.q[4] == p[0]) return t->e[i].q[5];') for post in ('if (p[2] == 1) return p[1]; return p[1] + t->base;','u8 r = p[1]; if (p[2] != 1) return r + t->base; return r;')])
B=[]
for w1 in ('float w = K1; if (e > t->len) w = e - t->len;','float w; if (e <= t->len) w = K1; else w = e - t->len;','float w = e > t->len ? e - t->len : K1;'):
 for tst in ('if ((a <= x && e > x) || w > x) c++;','if ((x >= a && x < e) || x < w) c++;','if (x >= a && x < e) c++; else if (x < w) c++;'):
  B.append('float e = a + b; '+w1+' int c = 0; int n = t->a.n; for (int i = 0; i < n; i++) { R* r = t->a[i]; int k = r->k.n; for (int j = 0; j < k; j++) { float x = r->k[j].t; '+tst+' } } return c;')
F('00f5ba90','extern const float K1;\nstruct K { float t; int y; };\nstruct R { int z; Ar<K> k; };\nstruct T { int z[3]; float len; int y[3]; Ar<R*> a; };\n','u32 @(T* t, float a, float b)',*B)
F('00e36d70','struct A { int z[23]; Ar<u32> a; };\nstatic inline bool has(u32 p, Ar<u32>& a) { int n = a.n; for (int i = 0; i < n; i++) { u32 x = a[i]; if (p >= x && p <= x + 512) return true; } return false; }\n','u32 @(u32 p, A* a, A* b)','bool f = a->a.n <= b->a.n; A* s = b; if (f) s = a; bool in = has(p, s->a); if (f == in) return (u32)a; return (u32)b;','bool f = true; if (a->a.n > b->a.n) f = false; A* s = f ? a : b; bool in = has(p, s->a); return f == in ? (u32)a : (u32)b;','bool f = !(a->a.n > b->a.n); A* s = f ? a : b; if (has(p, s->a) == f) return (u32)a; return (u32)b;')
F('00b69ab8','typedef __vector float vf;\nstruct O { '+vt(8,'void go()')+'};\nstruct AA { int cap; int n; O** a; O** b() { return a; } O** e() { return a + n; } };\nstruct M4 { vf v[4]; M4& operator=(const M4& o) { vf a = o.v[0], b = o.v[1], c = o.v[2], d = o.v[3]; v[0] = a; v[1] = b; v[2] = c; v[3] = d; return *this; } void set(const M4* o) { v[0] = o->v[0]; v[1] = o->v[1]; v[2] = o->v[2]; v[3] = o->v[3]; } };\nstruct T { int z[24]; M4 a; M4 b; AA l; };\n','void @(T* t)','AA* l = &t->l; t->b = t->a; O** e = l->e(); for (O** p = l->b(); e != p; p++) (*p)->go();','t->b = t->a; AA* l = &t->l; O** e = l->e(); for (O** p = l->b(); e != p; p++) (*p)->go();','t->b.set(&t->a); AA* l = &t->l; O** e = l->e(); for (O** p = l->b(); e != p; p++) (*p)->go();')
F('00f3fc20','struct V { '+vt(6,'void go(float)')+'int y[2]; u8 f; u8 g[7]; float t; };\nstruct T { int z[11]; Ar<V*> a; };\n','void @(T* t, float d)','Ar<V*>& a = t->a; int n = a.n; for (int i = 0; i < n; i++) { V* v = a[i]; if (v->f & 1) continue; v->t = d + v->t; v->go(d); }','Ar<V*>& a = t->a; int n = a.n; for (int i = 0; i < n; i++) { V* v = a[i]; if (!(v->f & 1)) { v->t += d; v->go(d); } }')
F('00dd5068','struct E { int z[3]; int k; };\nstruct T { int z[5]; u8 d; int y[3]; Ar<E> a; int w[4]; u8 m; };\nextern "C" void fn_00da39f8(int, void*, int, int*);\n','void @(T* t, void* x, int m)','t->m = m; Ar<E>& a = t->a; int f = m != 5; for (int i = 0; i < a.n; i++) fn_00da39f8(i, x, f, &a[i].k); t->d = 1;','Ar<E>& a = t->a; t->m = m; int f = m != 5; for (int i = 0; i < a.n; i++) fn_00da39f8(i, x, f, &a[i].k); t->d = 1;','Ar<E>& a = t->a; t->m = m; bool f = m != 5; for (int i = 0; i < a.n; i++) { fn_00da39f8(i, x, f, &a[i].k); } t->d = 1;')
F('00e5d800','struct W { int z[34]; int a, b; int lk; int y; u8 q; int x; int k; };\nstruct T { int z[17]; void* s; };\nstruct R { int z[2]; W* w; };\nextern "C" { void fn_00e0c700(W*, void*); void fn_00e3f518(W*, T*); void fn_00e05df0(W*); void fn_00e05e24(W*); }\n','void @(T* t, R* r)','W* w = r->w; w->lk++; fn_00e0c700(w, t->s); fn_00e3f518(w, t); if (--w->lk == 0 && !w->q) { if (w->a) fn_00e05e24(w); if (w->k == 1 && w->b) fn_00e05df0(w); }')
if __name__=='__main__':
  for a,it in C.items():
    flags(['-O3'] if a.startswith('00b') else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    go(a,it,1,24)
