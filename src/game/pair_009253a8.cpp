#include "wkc2.h"
struct E { int k, a; }; const E ta[] = {{0, 0x1b590200}, {6, 0x1bbd0200}, {10, 0x1e150100}, {14, 0x1ce90300}, {18, 0x1d4d0300}, {20, 0x1e790300}, {26, 0x1c210100}, {29, 0x206d0100}, {30, 0x20d10100}, {-1, 0}};
extern "C" const E* fn_009253a8(int k) { for (const E* e = ta; e->k != -1; e++) if (e->k == k) return e; return 0; }
