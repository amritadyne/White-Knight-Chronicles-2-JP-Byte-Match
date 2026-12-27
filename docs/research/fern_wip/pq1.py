import pl2,pk8,pm3
from pl2 import *
F.clear(); a='00ad2178'
i=pk8.T_.index('struct Nm {'); HB=pk8.T_[:i]
if 'void stub_any' not in HB: HB+='extern "C" void stub_any();\n'
HB=pm3.H4[:pm3.H4.index('struct M {')]; HB+='extern "C" void stub_any(); extern "C" void* memset(void*, int, __SIZE_TYPE__);\n'
h=HB+'''#include <altivec.h>
struct Nm { const char* s; u32 h; }; struct Bf { char s[256]; };
struct M { u64 z[5]; }; struct C { u64 z[3]; }; struct T; struct Op; struct Ev;
struct Md { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(Ev*); };
struct Op { Op* nx; u32 z[6]; u32 fl; u32 z1[5]; Nm n52; u32 z2; int ty; int er; Nm nm; u8 z3[68]; u16 a148; u16 z4; u8 z5[40]; void* a192; };
struct Ev { u32 z0, z1; Op* o; u32 z2[6]; int* ty; u16 k; u8 z3[22]; } __attribute__((aligned(16)));
struct T { u8 z[200]; M m; C s; u8 z1[64]; Md* md; u8 z2[192]; Op* volatile hd; };
struct SG { u32 z[2]; void* al; u16 mx; u16 z1; u32 z2[2]; u32 fl; }; @GD
extern "C" { void fn_00adfe40(M*); void fn_00adfd88(M*); void fn_00adfcd8(C*); bool fn_00ac85a8(const char*, Bf*); void fn_00acf114(Nm*, Bf*); void fn_00adea8c(const char*, ...); int fn_0105b048(void*); void fn_00ad9348(Op*); void fn_00ad9340(Op*);
static __attribute__((noinline)) Op* fn_00ad20bc(T* a0, Op* a1) { Op* r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
static inline Op* fail(T* t, Op* o, int e) { o->er = e; return fn_00ad20bc(t, o); }
static inline void cp(Nm* d, const Nm* n) { @D }
static inline bool rg(u32 p) { @R }
static inline void push(T* t, Op* o) { @P }
'''
B=h+'''Op* f(T* t, Op* o) { if (unlikely((o->fl & 0xffffc700) != 0)) { o->fl &= 14591; return fail(t, o, 0x80010707); }
if (@A) o->fl |= 32; if (unlikely(fn_0105b048(o->a192) != 0)) o->fl |= 64;
@N
if (unlikely((sg.fl & 1) != 0)) fn_00ad9348(o);
if (unlikely((o->fl & 0x80) != 0)) { @E if (o->ty != 10 && o->ty != 11 && o->ty != 6 && o->ty != 7 && o->ty != 17) ; else o->a148 = (o->fl & 12542) | o->a148; if (unlikely((sg.fl & 1) != 0)) fn_00ad9340(o); t->md->v5(&e); return fn_00ad20bc(t, o); }
push(t, o); fn_00adfe40(&t->m); fn_00adfcd8(&t->s); fn_00adfd88(&t->m); return o; }'''
o1=dict(GD=['extern SG sg __asm__("lbl_0141c5d8");'],
 D=['u32 s = (u32)n->s; u32 r = 0; if (*(const u8*)s != 0) r = s; d->h = n->h; d->s = (const char*)r;','u32 s = (u32)n->s; u32 r = 0; if (*(const u8*)s != 0) r = s; d->s = (const char*)r; d->h = n->h;','const char* s = n->s; const char* r = 0; if (*s) r = s; d->s = r; d->h = n->h;'],
 R=['return p - 0xc0000000u <= 0x10000000u || p > 0xdfffffffu;','return (p >= 0xc0000000u && p <= 0xd0000000u) || p > 0xdfffffffu;','if (p - 0xc0000000u <= 0x10000000u) return true; return p > 0xdfffffffu;'],
 A=['unlikely(rg((u32)o->a192))','rg((u32)o->a192)'],
 P=['Op* x; do { x = (Op*)ld((volatile u32*)&t->hd); o->nx = x; } while (unlikely(!cas((volatile u32*)&t->hd, (u32)x, (u32)o)));','Op* x; do { x = (Op*)ld((volatile u32*)&t->hd); o->nx = x; } while (unlikely((Op*)casi((volatile u32*)&t->hd, (u32)x, (u32)o) != x));'],
 N=['if (o->nm.s) { Bf b; if (unlikely(!fn_00ac85a8(o->nm.s, &b))) { fn_00adea8c("Op path too long or invalid: \'%s\'\\n", o->nm.s); return fail(t, o, 0x80010705); } fn_00acf114(&o->n52, &b); cp(&o->nm, &o->n52); } else fn_00acf114(&o->n52, 0);','if (o->nm.s) { Bf b; if (!fn_00ac85a8(o->nm.s, &b)) { fn_00adea8c("Op path too long or invalid: \'%s\'\\n", o->nm.s); return fail(t, o, 0x80010705); } fn_00acf114(&o->n52, &b); cp(&o->nm, &o->n52); } else fn_00acf114(&o->n52, 0);'],
 E=['Ev e; memset(&e, 0, 64); e.k = 128; e.ty = &o->ty; e.o = o;','Ev e = {0}; e.k = 128; e.ty = &o->ty; e.o = o;','Ev e; __builtin_memset(&e, 0, sizeof e); e.k = 128; e.ty = &o->ty; e.o = o;'])
def g1(c):
    s=B
    for k in ('GD','D','R','A','P','N','E'): s=s.replace('@'+k+('' if k!='GD' else ''),c[k]) if k!='D' else s.replace('{ @D }','{ '+c[k]+' }')
    return s
if __name__=='__main__':
    s=g1({k:v[0] for k,v in o1.items()}); open('build/try/pq.cpp','w').write('#include "wkc2.h"\n'+s+'\n// as ._Z1fP1TP2Op 00ad2178\n')
    desc(a,o1,g1,60)
