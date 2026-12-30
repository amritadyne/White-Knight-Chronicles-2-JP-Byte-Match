#include "wkc2.h"
struct hkBool { char v; hkBool(bool b) : v(b) {} };
struct Bf { int o; u32 w[1]; };
struct X { hkBool xg(const Bf& b, u32 i) __asm__("xg"); };
hkBool X::xg(const Bf& b, u32 i) { u32 q = i / 31; return (((const u32*)&b)[q + b.o + 1] & (1 << (i - q * 31))) != 0; }
// as .xg 00ddb038
