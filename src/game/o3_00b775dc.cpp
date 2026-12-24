extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
typedef unsigned char u8; enum E { E7 = 7, E8, E9, E10, E11, E12 };
static inline bool isz(u8 f) { switch (f) { case 129: case 130: case 131: case 132: case 133: case 134: case 135: case 136: case 139: case 143: case 148: case 149: case 151: case 152: case 153: case 154: case 155: case 156: case 157: case 158: case 159: case 173: case 174: return false; } return true; }
E f_00b775dc(u8 a, u8 f_, bool b, bool c) { u32 r = 7; if (c && !b) { bool z = isz(f_); switch (a) { case 0: if (z) r = 10; break; case 3: if (z) r = 11; break; case 4: r = z ? 10 : 8; break; case 5: r = z ? 12 : 8; break; } } return (E)r; }
// as ._Z10f_00b775dchhbb 00b775dc
