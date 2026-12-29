#include "wkc2.h"
struct TB { int v[36]; }; extern const TB g_011b8b18;
extern "C" int fn_007e5154(void*, int id, u16* out) { TB t = g_011b8b18; int* p = t.v; for (;;) { if (*p == 102 || *p == 105 || *p == 108 || *p == 111 || *p == 114 || *p == 117 || *p == 120) *out = 0; else if (*p == 103 || *p == 106 || *p == 109 || *p == 112 || *p == 115 || *p == 118 || *p == 121) *out = 1; else if (*p == 104 || *p == 107 || *p == 110 || *p == 113 || *p == 116 || *p == 119 || *p == 122) *out = 2; if (*p == 0) return 0; if (*p == id) return 1; p++; } }
