import pl2,pk8,pm3
from pl2 import *
F.clear(); a='00ad0428'
h=pm3.H4[:pm3.H4.index('struct M {')]+'''extern "C" void* fn_00bc80a0(void*, int, u32);
struct Ev; struct T; struct Op;
struct Md { virtual void v0(); virtual void v1(); virtual void v2(Ev*); u32 z[34]; u32 n; };
struct Op { u32 z[2]; s64 dl; s8 pr; u8 z1[31]; u32 fl; u32 z2[3]; int ty; u32 z3[15]; s64 a128; };
struct Ev { u32 z[9]; int* ty; u32 z1[2]; @X; int* q; u32 z2[2]; } __attribute__((aligned(16)));
struct T { u8 z[328]; Md* md; u8 z1[160]; s64* w; };
static inline bool isf(const int* p) { return (u32)(*p - 10) <= 1 || *p == 6 || *p == 7 || *p == 17; }
static inline bool isw(int p) { switch (p) { case 10: case 11: case 6: case 7: case 17: return true; } return false; }
bool f(T* t, Op* o, s8* pri, int* cnt, s64* tm, void* x) { @C @V @L @P }
'''
o1=dict(X=['void* x'],
 C=['if (unlikely((o->fl & 0x200) != 0)) return false; if (unlikely(o->a128 == 0) && @I) return false;','if (unlikely((o->fl & 0x200) != 0) || (unlikely(o->a128 == 0) && @I)) return false;'],
 I=['isf(&o->ty)','isw(o->ty)','(o->ty == 10 || o->ty == 11 || o->ty == 6 || o->ty == 7 || o->ty == 17)'],
 V=['u32 n = t->md->n; Ev e = {0}; @E','Ev e = {0}; u32 n = t->md->n; @E'],
 E=['e.x = x; e.ty = &o->ty; e.q = (int*)__builtin_alloca(n * 4); fn_00bc80a0(e.q, 0, n * 4); t->md->v2(&e);','e.ty = &o->ty; e.x = x; e.q = (int*)__builtin_alloca(n * 4); fn_00bc80a0(e.q, 0, n * 4); t->md->v2(&e);','int* q = (int*)__builtin_alloca(n * 4); e.x = x; e.ty = &o->ty; e.q = q; fn_00bc80a0(q, 0, n * 4); t->md->v2(&e);','int q[n]; e.x = x; e.ty = &o->ty; e.q = q; fn_00bc80a0(q, 0, n * 4); t->md->v2(&e);','int q[n]; e.x = x; e.ty = &o->ty; e.q = q; fn_00bc80a0(q, 0, sizeof q); t->md->v2(&e);','int* q = (int*)(((u32)__builtin_alloca(n * 4 + 15) + 15) & ~15); e.x = x; e.ty = &o->ty; e.q = q; fn_00bc80a0(q, 0, n * 4); t->md->v2(&e);'],
 L=['for (u32 i = 0; i < n; i++) *tm += e.q[i] * t->w[i];','for (u32 i = 0; i < n; i++) *tm = *tm + t->w[i] * e.q[i];','for (u32 i = 0; i < n; i++) *tm += (s64)e.q[i] * t->w[i];','for (int i = 0; i < n; i++) *tm += e.q[i] * t->w[i];'],
 P=['if (pri && cnt) { bool l = *tm > o->dl; if (unlikely(l)) { @R } } return false;','if (pri == 0 || cnt == 0) return false; bool l = *tm > o->dl; if (!unlikely(l)) return false; @R','if (pri && cnt && unlikely(*tm > o->dl)) { @R } return false;'],
 R=['if (o->pr > *pri) { *pri = o->pr; *cnt = 1; } else if (o->pr == *pri) ++*cnt; return true;','if (o->pr > *pri) { *pri = o->pr; *cnt = 1; return true; } if (o->pr == *pri) *cnt += 1; return true;'])
def g1(c):
    s=h
    for k in 'XCIVELPR': s=s.replace('@'+k,c[k])
    return s
if __name__=='__main__': 
    s=g1({k:v[0] for k,v in o1.items()}); open('build/try/pt.cpp','w').write('#include "wkc2.h"\n'+s+'\n// as ._Z1fP1TP2OpPaPiPxPv 00ad0428\n')
    desc(a,o1,g1,80)
