#include "wkc2.h"
struct V { int t, v; }; struct R { char p[16]; u32 v[8]; }; struct M { R* z; int a, cur; R* recs; }; extern M* g_014faac8; extern "C" int fn_00041b4c(V*); 
extern "C" int fn_00446c08(V* args) { if (!g_014faac8->z) return 0; R* r = &g_014faac8->recs[g_014faac8->cur]; for (u32 i = 0; i < 8; i++) { ((R*)((u32*)r + i))->v[0] = fn_00041b4c(args++); } return 1; }
