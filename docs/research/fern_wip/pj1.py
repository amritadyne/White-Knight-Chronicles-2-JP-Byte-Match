from pb1 import *
F.clear()
DP='''static inline s32 ll(volatile s32* p) { s32 v; __asm__ volatile("lwarx %0,0,%1" : "=r"(v) : "b"((u32)p)); return v; }
'''
a='00acf26c'
T0='struct Q { u8 z[140]; u32 n; }; struct T { u8 z[328]; Q* q; u8 z1[160]; s64* w; s64 mx; u8 z2[48]; @V u32 cnt; };\n'
import re
E=open(S+'/hkok/00acf3b0.cpp').read() if os.path.exists(S+'/hkok/00acf3b0.cpp') else ''
print(E[:1800])
a='00ade8f8'
add(a,V('extern "C" { s64 fn_00bcddb0(s64*); void* fn_00bcdd70(s64*); s64 fn_00bcdda0(void*); void* fn_00bcdcc0(s64*); }\nstruct Tk { int off; int z; double fr; }; extern Tk tk __asm__("lbl_015502a0");\nstatic inline u64 tbf() { register u64 r11 __asm__("11") = 147; register u64 r3 __asm__("3"); __asm__ volatile("sc" : "=r"(r3), "+r"(r11) : : "r0","r4","r5","r6","r7","r8","r9","r10","r12","lr","ctr","xer","cr0","cr1","cr5","cr6","cr7","memory"); return r3; }\nstruct Tz { Tz() { tk.fr = tbf() / @0; @1 } };\nstatic Tz tz __attribute__((init_priority(65535)));\n',['1000.0','1000.0f'],['s64 t = fn_00bcddb0(0); s64 a = fn_00bcdda0(fn_00bcdd70(&t)); tk.off = a - fn_00bcdda0(fn_00bcdcc0(&t));','s64 t; t = fn_00bcddb0(0); s64 a = fn_00bcdda0(fn_00bcdd70(&t)); s64 b = fn_00bcdda0(fn_00bcdcc0(&t)); tk.off = a - b;']))
F[a]=[x.replace(' __attribute__((init_priority(65535)))','')+'// as ._Z41__static_initialization_and_destruction_0ii 0' for x in F[a]]
if __name__=='__main__': run(1500)
