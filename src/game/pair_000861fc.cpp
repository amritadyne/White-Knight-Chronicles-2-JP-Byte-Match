#include "wkc2.h"
struct R { int t; const u8* b; const u8* e; };
extern "C" {
extern "C" static inline bool al(u8 c) { return c == 95 || (u8)(c - 97) <= 25 || (u8)(c - 65) <= 25; } static inline bool an(u8 c) { return c == 95 || (u8)(c - 48) <= 9 || (u8)(c - 97) <= 25 || (u8)(c - 65) <= 25; } int fn_000861fc(R* r, const u8* s) { int r1 = 0; if (al(*s)) { const u8* p = s + 1; r->b = s; r->t = 2; while (an(*p)) p++; r->e = p; r1 = 1; } return r1; }
}
