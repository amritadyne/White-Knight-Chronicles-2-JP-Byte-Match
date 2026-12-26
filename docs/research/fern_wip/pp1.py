import pl2,pk8
from pl2 import *
import pclimb,sys
F.clear(); a='00ad1df4'
i=pk8.T_.index('struct Nm {'); HB=pk8.T_[:i]
if 'void stub_any' not in HB: HB+='extern "C" void stub_any();\n'
h=HB+'''struct Nm { const char* s; u32 h; }; struct Bf { char s[256]; u64 a, b; };
struct V { u32 a, b, c; u64 d; u32 e; void set(const V* p) { @V } }; extern const V nv __asm__("lbl_0153d210");
struct M { u64 z[5]; }; struct T; struct Fh;
struct Al { virtual void* v0(u32, u32, int, int); virtual void v1(void*, u32, int, int); };
struct T { u32 z[4]; M m; u8 z1[512]; Fh* fr; Fh* hd; u32 cnt; u32 z2; u32 mx; };
struct Fh { u32 z0, z1; T* t; Fh* nx; V v; Nm nm; u64 z2; s64 pos; s64 sz; u32 fl; int n; @Q };
struct SG { u32 z[2]; Al* al; u16 mx; }; extern SG sg __asm__("lbl_0141c5d8");
extern "C" { bool fn_00c5f334(T*); void fn_00adfe40(M*); void fn_00adfd88(M*); void fn_00ae2704(void*); void fn_00ae268c(Fh*); bool fn_00ac85a8(const char*, Bf*); void fn_00acf114(Nm*, Bf*); void fn_00adea8c(const char*, ...);
static __attribute__((noinline)) Al* fn_00acf1b0(T* a) { Al* r; __asm__("" : "=r"(r) : "r"(a)); stub_any(); return r; } }
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
static inline Fh* pop(Fh** p) { Fh* o = *p; if (o) { *p = o->nx; o->nx = 0; } return o; }
static inline void push(Fh** p, Fh* h) { h->nx = *p; *p = h; }
'''
B=h+'Fh* f(T* t, u32 fl, const char* path) { Fh* h = 0; if (@O(fn_00c5f334(t))) { fn_00adfe40(&t->m); @P if (h) { @I Bf b; if (unlikely(!fn_00ac85a8(path, &b))) { fn_00adea8c("Filehandle path too long or invalid: \'%s\'\\n", path); if (@N) { fn_00ae268c(h); fn_00acf1b0(t)->v1(h, 0x10300003, 0, 0); } else push(&t->fr, h); h = 0; } else { fn_00acf114(&h->nm, &b); if (@N) h->fl |= 0x80; @C push(&t->hd, h); } } fn_00adfd88(&t->m); } return h; }'
St=['h->sz = 0;','h->z2 = 0;','h->pos = 0;','h->n = 0;','h->fl = fl;','h->v.set(&nv);','h->t = t;']
o1=dict(V=['a = p->a; b = p->b; c = p->c; d = p->d; e = p->e;','const V& o = *p; a = o.a; b = o.b; c = o.c; d = o.d; e = o.e;','e = p->e; a = p->a; b = p->b; c = p->c; d = p->d;'],
 Q=['u32 q[1]; Fh() { fn_00ae2704(q); }','struct Q { u32 q; } q;'],
 O=['likely','unlikely',''], N=['unlikely(fresh)','fresh'],
 P=['bool fresh = false; if (!(fl & 0x80)) h = pop(&t->fr); if (h == 0) { @A fresh = true; }','bool fresh; if ((fl & 0x80) == 0 && likely(t->fr != 0)) { h = pop(&t->fr); fresh = false; } else { @A fresh = true; }','int fresh = 0; if ((fl & 0x80) == 0) h = pop(&t->fr); if (h == 0) { @A if (h) fresh = 1; }','bool fresh = false; if (!(fl & 0x80)) h = pop(&t->fr); if (unlikely(h == 0)) { @A fresh = true; }','bool fresh = false; if (!(fl & 0x80)) h = pop(&t->fr); if (unlikely(h == 0)) { @A fresh = h != 0; }'],
 A=['h = (Fh*)fn_00acf1b0(t)->v0(sg.mx + sizeof(Fh), 0x10300003, 0, 0); if (h) fn_00ae2704((char*)h + 88);','void* q = fn_00acf1b0(t)->v0(sg.mx + 88, 0x10300003, 0, 0); h = (Fh*)q; if (likely(q != 0)) fn_00ae2704((char*)h + 88);','h = (Fh*)fn_00acf1b0(t)->v0(sg.mx + 88, 0x10300003, 0, 0); if (likely(h != 0)) fn_00ae2704((char*)h + 88);','h = (Fh*)fn_00acf1b0(t)->v0(sg.mx + 88, 0x10300003, 0, 0); if (h) fn_00ae2704((char*)h + 88);'],
 C=['if (++t->cnt > t->mx) t->mx = t->cnt;','t->cnt++; if (t->mx < t->cnt) t->mx = t->cnt;','u32 c = ++t->cnt; if (t->mx < c) t->mx = c;'],
 I=[' '.join(St)]+[x for x in perms(St,30)])
def gn(c):
    s=B
    for k in 'QOPACINV': s=s.replace('@'+k,c[k])
    if '()' in c['Q']: s=s.replace('sizeof(Fh)','88')
    return s
if __name__=='__main__': desc(a,o1,gn,90)
