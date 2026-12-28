#include "wkc2.h"
extern "C" { s64 fn_00bcddb0(s64*); void* fn_00bcdd70(s64*); s64 fn_00bcdda0(void*); void* fn_00bcdcc0(s64*); }
struct Tk_00ade8f8 { int off; int z; double fr; }; extern Tk_00ade8f8 tk __asm__("lbl_015502a0");
static inline u64 tbf() { register u64 r11 __asm__("11") = 147; register u64 r3 __asm__("3"); __asm__ volatile("sc" : "=r"(r3), "+r"(r11) : : "r0","r4","r5","r6","r7","r8","r9","r10","r12","ctr","xer","cr0","cr1","cr5","cr6","cr7","memory"); return r3; }
struct Tz_00ade8f8 { Tz_00ade8f8() { tk.fr = (double)tbf() / 1000000000.0; s64 t = fn_00bcddb0(0); s64 a = fn_00bcdda0(fn_00bcdd70(&t)); tk.off = a - fn_00bcdda0(fn_00bcdcc0(&t)); } }; Tz_00ade8f8 n_00ade8f8;
// as ._Z41__static_initialization_and_destruction_0ii 00ade8f8
