import pw1,pk8
from pw1 import *
F.clear(); a='00ad5620'
h=H0+'''struct T; struct Op { Op* nx; u32 z; s64 dl; u8 z1[32]; volatile u32 st; u8 z2[148]; s64 tm; };
struct Al { u8 z[136]; @Nt; }; struct T { u8 z[328]; Al* al; u8 z1[164]; s64 a496; u8* p; u32 z2; s64 a512; u8 z3[8]; Op* q; };
extern "C" { void* fn_00bc8580(void*, const void*, u32);
static __attribute__((noinline)) bool fn_00ad0428(T* a0, Op* a1, s8* a2, u32* a3, s64* a4, u8* a5) { u32 r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2), "r"(a3), "r"(a4), "r"(a5) : "memory"); stub_any(); return r; }
static __attribute__((noinline)) void fn_00ad0674(T* a0, Op* a1) { __asm__("" : : "r"(a0), "r"(a1)); stub_any(); }
static __attribute__((noinline)) void fn_00ad54e4(T* a0, Op* a1) { __asm__("" : : "r"(a0), "r"(a1)); stub_any(); } }
typedef __SIZE_TYPE__ Z;
static inline Op* tk(Op** p) { Op* o = *p; *p = o->nx; o->nx = 0; return o; }
static inline void ps(Op** p, Op* o) { o->nx = *p; *p = o; }
void f(T* t) { @A @I @H
@W { Op* o = *pp; if (unlikely((o->st & 0x200) != 0)) { @M } else { s8 old = pri; if (fn_00ad0428(t, o, &pri, &cnt, &tm, buf)) { @C } @E } }
@F }
'''
o1=dict(Nt=['int n','u32 n'],
 A=['int n = t->al->n; u8* buf = (u8*)__builtin_alloca(n); fn_00bc8580(buf, t->p, n);','u8 buf[t->al->n]; fn_00bc8580(buf, t->p, t->al->n);','u8* buf = (u8*)__builtin_alloca(t->al->n); fn_00bc8580(buf, t->p, t->al->n);','u8* buf = (u8*)__builtin_alloca((t->al->n + 15) & ~15); fn_00bc8580(buf, t->p, t->al->n);'],
 I=['s8 pri = -128; u32 cnt = 0; s64 tm = t->a496 + t->a512; Op** best = 0; s64 bd = 0; Op* can = 0;','s64 tm = t->a512 + t->a496; s8 pri = -128; u32 cnt = 0; Op** best = 0; s64 bd = 0; Op* can = 0;','s8 pri = -128; s64 tm = t->a512 + t->a496; u32 cnt = 0; Op** best = 0; s64 bd = 0; Op* can = 0;'],
 H=['Op** pp = &t->q;','Op** const hd = &t->q; Op** pp = hd;'],
 W=['while (*pp)','for (; *pp != 0; )'],
 M=['ps(&can, tk(pp));','*pp = o->nx; o->nx = can; can = o;','Op* k = tk(pp); k->nx = can; can = k;','*pp = o->nx; ps(&can, o);'],
 C=['s64 d = tm - (*pp)->dl; if (old != pri || d > bd || best == &t->q) { best = pp; bd = d; }','s64 d = tm - o->dl; if (old != pri || d > bd || best == &t->q) { best = pp; bd = d; }','s64 d = tm - (*pp)->dl; if (old != pri || bd < d || &t->q == best) { bd = d; best = pp; }'],
 E=['(*pp)->tm = tm; pp = &(*pp)->nx;','Op* w = *pp; w->tm = tm; pp = &w->nx;','o->tm = tm; pp = &o->nx;'],
 F=['if (best != &t->q && best != 0) fn_00ad0674(t, tk(best)); if (unlikely(can != 0)) fn_00ad54e4(t, can);','bool z = can == 0; if (best != &t->q && best != 0) fn_00ad0674(t, tk(best)); if (!likely(z)) fn_00ad54e4(t, can);','bool z = can != 0; if (best != &t->q && best) { fn_00ad0674(t, tk(best)); } if (unlikely(z)) fn_00ad54e4(t, can);'])
def g1(c):
    s=h
    for k in ('Nt','A','I','H','W','M','C','E','F'): s=s.replace('@'+k,c[k])
    return s
if __name__=='__main__':
    open('build/try/py.cpp','w').write('#include "wkc2.h"\n'+g1({k:v[0] for k,v in o1.items()})+'\n// as ._Z1fP1T 00ad5620\n')
    desc(a,o1,g1,80)
