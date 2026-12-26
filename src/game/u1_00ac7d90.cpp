extern "C" void stub_any();
#include "wkc2.h"
extern const u16* ct __asm__("lbl_01435078");
extern int pad0_; extern int pad1_; extern int pad2_; extern int pad3_;
static inline int up(int c) { return ct[c] & 2; }
static inline int lo(int c) { return up(c) ? c + 32 : c; }
int f_00ac7d90(const char* a, const char* b, u32 n) { do { if (lo(*a) != lo(*b++)) return lo(*a) - lo(*--b); if (*a++ == 0) break; } while (--n != 0); return 0; }
// as ._Z10f_00ac7d90PKcS0_j 00ac7d90
