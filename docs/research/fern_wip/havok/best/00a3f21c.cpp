#include "wkc2.h"
u32 f(const char* s) { u32 ip = 0; if (s) { u8* p = (u8*)&ip; int v = 0; char c; while ((c = *s++) != 0) { if (c == 46) { p[0] = p[1]; p[1] = p[2]; p[2] = p[3]; p[3] = v; v = 0; } else if (c >= 48 && c <= 57) v = v * 10 + c - 48; } p[0] = p[1]; p[1] = p[2]; p[2] = p[3]; p[3] = v; } return ip; }
// as ._Z1fPKc 00a3f21c
