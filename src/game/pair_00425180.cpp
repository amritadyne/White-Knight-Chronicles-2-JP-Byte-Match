#include "wkc2.h"
struct R { u32 a; }; struct A;
extern "C" static R __attribute__((noinline)) stub_00423c50(A* p0, u32 p1) { R r; __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(&r) : "memory"); return r; }
extern "C" u8 fn_004315e4(R*);
extern "C" signed char fn_00431670(R*, int);
extern "C" bool fn_00425180(A* a, u8* b) { R r = stub_00423c50(a, 0x7E496729); if (!fn_004315e4(&r)) return false; b[0] += fn_00431670(&r, 0); b[1] += fn_00431670(&r, 1); b[2] += fn_00431670(&r, 2); b[3] += fn_00431670(&r, 3); b[4] += fn_00431670(&r, 4); b[5] += fn_00431670(&r, 5); b[6] += fn_00431670(&r, 6); b[7] += fn_00431670(&r, 7); b[8] += fn_00431670(&r, 8); return true; }
