#include "wkc2.h"
// only the first entry of the table is known from the code; the other entries are placeholders
extern "C" struct E { int id; int k; int s; }; extern "C" { static const E g_01365760[] = { { 1, 1, 1 }, { 2, 2, 1 }, { 5, 3, 1 }, { 0, 0, 0 } }; const E* fn_009ba87c(int k) { for (const E* e = g_01365760; e->s; e++) if (e->k == k) return e; return 0; } }