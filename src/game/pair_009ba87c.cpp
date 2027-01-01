#include "wkc2.h"
// only the first entry of the table is known from the code; the other entries are placeholders
extern "C" const char g_011ffa88[], g_011ffa98[], g_011ffaa8[], g_011ffab8[], g_011ffad0[];
extern "C" { void fn_009bb778(); void fn_009bb7e4(); void fn_009bb850(); void fn_009bb8bc(); void fn_009bb928(); }
extern "C" struct E { const char* id; int k; void (*s)(); }; extern "C" { static const E g_01365760[] = {{g_011ffa88, 1, fn_009bb928}, {g_011ffa98, 2, fn_009bb8bc}, {g_011ffaa8, 3, fn_009bb850}, {g_011ffab8, 4, fn_009bb7e4}, {g_011ffad0, 5, fn_009bb778}, {0, 0, 0}}; const E* fn_009ba87c(int k) { for (const E* e = g_01365760; e->s; e++) if (e->k == k) return e; return 0; } }