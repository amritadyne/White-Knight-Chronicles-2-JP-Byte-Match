import pl2,pk8,pm3,pm6
from pl2 import *
import pclimb
F.clear(); a='00acf5e4'
H0=pm3.H4[:pm3.H4.index('struct M {')]
if 'void stub_any' not in H0: H0+='extern "C" void stub_any();\n'
h=H0+'''struct T; struct Op; extern "C" void fn_00aca484(Op*, void*);
struct At { s64 dl; u64 b; u32 c; u32 fl; u64 d; u64 e; };
struct Al { virtual void* v0(u32, u32, int, int); virtual void v1(void*, u32, int, int); };
struct Op { Op* nx; u32 z; At at; u32 z1[3]; u32 seq; u8 z2[92]; T* t; u8 z3[72]; @K };
struct T { u8 z[364]; volatile u32 run; u8 z1[152]; Op* volatile fr; u8 z2[20]; volatile u32 n; u8 z3[8]; volatile u32 mx; };
struct SG { u32 z[2]; Al* al; u16 mx; }; extern SG sg __asm__("lbl_0141c5d8");
struct G2 { T* t; volatile u32 seq; }; @G
extern "C" { bool fn_00c5f334(T*); void fn_00aca3e8(Op*); void fn_00aca484(Op*, void*); void fn_00adea8c(const char*, ...);
static __attribute__((noinline)) Al* fn_00acf1b0(T* a) { Al* r; __asm__("" : "=r"(r) : "r"(a)); stub_any(); return r; } }
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
typedef Op* volatile VP;
static inline u32 fadd(volatile u32* p, u32 d) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o + d))); return o; }
static inline u32 fad2(volatile u32* p, u32 d) { u32 o; do { o = ld(p); } while (!cas(p, o, o + d)); return o; }
static inline Op* pop(VP* p) { @P }
static inline void mxs(volatile u32* p, u32 v) { @X }
Op* f(T* t, At* at) { if (unlikely(!fn_00c5f334(t)) || unlikely(ld(&t->run) == 0)) return 0; bool pr = false; if (at) { u32 fl = at->fl; if (unlikely((fl & 0xffffc700) != 0)) { fn_00adea8c(MSG, (int)fl, 14591); } pr = @B; }
@O
fn_00aca3e8(o); o->t = t; if (at) o->at = *at; @Q; o->at.fl &= ~0x800; if (unlikely(pr)) o->at.fl |= 0x800; add(&t->n, 1); mxs(&t->mx, ld(&t->n)); return o; }
'''
AL='fn_00acf1b0(t)->v0(sg.mx + 232, 0x10400303, 0, 0)'
o1=dict(K=['Op(int) { fn_00aca484(this, this + 1); }'],G=['extern G2 g __asm__("lbl_0153d244");','G2 g __asm__("lbl_0153d244");'],
 P=['Op* o; do { o = (Op*)ld((volatile u32*)p); if (o == 0) return 0; } while (unlikely(!cas((volatile u32*)p, (u32)o, (u32)o->nx))); o->nx = 0; return o;','Op* o; do { o = (Op*)ld((volatile u32*)p); if (o == 0) break; } while (unlikely(!cas((volatile u32*)p, (u32)o, (u32)o->nx))); if (o) o->nx = 0; return o;','for (;;) { Op* o = (Op*)ld((volatile u32*)p); if (o == 0) return 0; if (likely(cas((volatile u32*)p, (u32)o, (u32)o->nx))) { o->nx = 0; return o; } }'],
 X=['u32 c = ld(p); while (v > c) { if (cas(p, c, v)) break; c = ld(p); }','for (u32 c = ld(p); v > c; c = ld(p)) if (cas(p, c, v)) return;','u32 c; do { c = ld(p); if (v <= c) return; } while (!cas(p, c, v));','u32 c; do { c = ld(p); } while (v > c && !cas(p, c, v));'],
 B=['(fl & 0x800) != 0','(fl >> 11) & 1','(at->fl & 0x800) != 0'],
 O=['Op* o = 0; if (!unlikely(pr)) o = pop(&t->fr); if (o == 0) { void* q = %s; o = likely(q != 0) ? new (q) Op(1) : 0; if (o == 0) return 0; pr = true; }'%AL,'Op* o = 0; if (!unlikely(pr)) o = pop(&t->fr); if (o == 0) { void* q = %s; if (unlikely(q == 0)) return 0; o = new (q) Op(1); pr = true; }'%AL,'Op* o = unlikely(pr) ? 0 : pop(&t->fr); if (o == 0) { void* q = %s; if (unlikely(q == 0)) return 0; o = new (q) Op(1); pr = true; }'%AL],
 Q=['o->seq = fadd(&g.seq, 1)','o->seq = fad2(&g.seq, 1)'])
def g1(c):
    s=h
    for k in 'KGPXBOQ': s=s.replace('@'+k,c[k])
    return s.replace('MSG','"Invalid fios::opattr_t.opflags: 0x%08X     Valid mask: 0x%08X\\n"')
if __name__=='__main__': 
    s=g1({k:v[0] for k,v in o1.items()}); open('build/try/pw.cpp','w').write('#include "wkc2.h"\n'+s+'\n// as ._Z1fP1TP2At 00acf5e4\n')
    desc(a,o1,g1,60)
