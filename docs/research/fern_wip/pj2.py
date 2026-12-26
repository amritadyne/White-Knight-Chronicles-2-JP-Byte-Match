from pb1 import *
F.clear()
E=open(S+'/hkok/00acf3b0.cpp').read(); AT=E[E.index('#include <ppu_int'):E.index('struct T {')]
a='00acf26c'
h=AT+'struct Q { u8 z[140]; u32 n; }; struct T { u8 z[328]; Q* q; u8 z1[160]; s64* w; s64 mx; u8 z2[48]; volatile u32 cnt; };\nstatic inline u32 inc(volatile u32* p) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o + 1))); return o; }\nstatic inline s64 ab(s64 v) { return v < 0 ? -v : v; }\nstatic inline s64 mx0(s64 v) { return v & (~v >> 63); }\n'
add(a,V(h+'void f(T* t, const int* k, s64 v) { @0 u32 n = t->q->n; s64 sw = 0, s = 0; for (u32 i = 0; i < n; i++) { @1 } if (sw != 0) { @2 for (u32 i = 0; i < n; i++) { @3 } if (ld(&t->cnt) > 1000) { @4 } } }',['add(&t->cnt, 1);','inc(&t->cnt);'],['s += k[i]; sw += k[i] * t->w[i];','s64 x = k[i]; s += x; sw += x * t->w[i];'],['s64 d = (v - sw) / 10; s64 q = d / s;','sw = (v - sw) / 10; s64 q = sw / s;'],['t->w[i] = mx0(q * k[i] + t->w[i]);','s64 y = t->w[i] + q * k[i]; t->w[i] = y < 0 ? 0 : y;','s64 y = t->w[i] + q * k[i]; t->w[i] = y > 0 ? y : 0;'],['s64 e = ab(@5); if (t->mx < e) t->mx = e;'],['@5']))
F[a]=[x.replace('@5','sw' if 'sw = (v' in x else 'd').replace('sw != 0) {','s != 0) {') for x in F[a]]
a='00ade8f8'
SC='static inline u64 tbf() { register u64 r11 __asm__("11") = 147; register u64 r3 __asm__("3"); __asm__ volatile("sc" : "=r"(r3), "+r"(r11) : : "r0","r4","r5","r6","r7","r8","r9","r10","r12","ctr","xer","cr0","cr1","cr5","cr6","cr7","memory"); return r3; }\n'
for tk in ('extern Tk tk __asm__("lbl_015502a0");','Tk tk __asm__("lbl_015502a0");'):
  for c in ('1000.0f','1000000.0f'):
    for b in ('s64 t = fn_00bcddb0(0); s64 a = fn_00bcdda0(fn_00bcdd70(&t)); tk.off = a - fn_00bcdda0(fn_00bcdcc0(&t));','s64 t = fn_00bcddb0(0); int a = fn_00bcdda0(fn_00bcdd70(&t)); tk.off = a - (int)fn_00bcdda0(fn_00bcdcc0(&t));'):
      add(a,'extern "C" { s64 fn_00bcddb0(s64*); void* fn_00bcdd70(s64*); s64 fn_00bcdda0(void*); void* fn_00bcdcc0(s64*); }\nstruct Tk { int off; int z; double fr; Tk(); }; '+tk+'\n'+SC+'static inline double fq() { return tbf() / %s; }\nTk::Tk() { }\nstruct Tz { Tz() { tk.fr = fq(); %s } }; static Tz tz;\n// as ._GLOBAL__I_lbl_015502a0 0'%(c,b))
      add(a,'extern "C" { s64 fn_00bcddb0(s64*); void* fn_00bcdd70(s64*); s64 fn_00bcdda0(void*); void* fn_00bcdcc0(s64*); }\nstruct Tk { int off; int z; double fr; }; '+tk+'\n'+SC+'static inline double fq() { return tbf() / %s; }\nvoid f(int i, int p) { if (i == 1 && p == 65535) { tk.fr = fq(); %s } }'%(c,b))
if __name__=='__main__': run(1500)
