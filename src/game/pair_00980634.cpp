#include "wkc2.h"
enum R { A, B, C, D, E, D5, Z = 7 }; 
extern "C" R fn_00980634(void* z, const u8* p) { if (!p) return A; switch (p[20]) { case 1: return C; case 2: return D; case 3: return D5; case 9: return E; default: return A; } return A; }
