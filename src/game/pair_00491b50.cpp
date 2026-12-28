#include "wkc2.h"
struct Q { u32 z; bool f; char p[3]; void* a; void* b; int n; void* c; }; extern "C" Q* g_00491b50_0;
extern "C" {
extern "C" int fn_00491b50() { Q* q = g_00491b50_0; if (!q->c || !q->b || !q->a) return 0; if (q->f != 0) q->n = q->n + 1; q->f = 0; return 1; }
}
