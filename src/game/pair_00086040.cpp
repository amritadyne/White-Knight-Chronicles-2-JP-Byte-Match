#include "wkc2.h"
#include "wkc2.h"
static inline bool ld(const char* p) { u8 c = *p; return (c >= 0x81 && c <= 0x9f) || (c >= 0xe0 && c <= 0xfc); }
static inline int low(signed char c) { return c >= 65 && c <= 90 ? c + 32 : c; }
struct T { int k; const char* a; const char* b; };
extern "C" int fn_00086040(T* t, const char* s, int k) { const char* p = s; while (*p) { if (ld(p) && p[1]) { p += 2; continue; } if (*p == 10) { p++; break; } p++; } t->k = k; t->a = s; t->b = p; return 1;}
