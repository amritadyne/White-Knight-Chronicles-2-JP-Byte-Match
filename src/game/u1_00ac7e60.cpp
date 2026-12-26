extern "C" void stub_any();
#include "wkc2.h"
extern const u16* ct __asm__("lbl_01435078");
extern int pad0_; extern int pad1_; extern int pad2_; extern int pad3_; extern int pad4_; extern int pad5_; extern int pad6_;
static inline int up(int c) { return ct[c] & 2; }
static inline int lo(int c) { return up(c) ? c + 32 : c; }
int f_00ac7e60(const char* a, const char* b) { while (lo(*a) == lo(*b++)) if (*a++ == 0) return 0; return lo(*a) - lo(*--b); }
// as ._Z10f_00ac7e60PKcS0_ 00ac7e60
