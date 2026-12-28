#include "wkc2.h"
extern "C" { int fn_00bc3120(char*, const char*, int); void* fn_000769b4(void*, const char*, int, int, int, int); extern const char * const g_00639efc_0; extern char g_00639efc_1[]; } static inline void* look(const char* b) { return fn_000769b4(g_00639efc_1, b, 0, -1, 0, 0); }
extern "C" {
void* fn_00639efc(void* s, int i) { char b[32]; int n = i + 1; fn_00bc3120(b, g_00639efc_0, n); return look(b); }
}
