#include "wkc2.h"
u32 f_00a3f21c(const char* s) { u32 ip = 0; if (s) { unsigned long long h__ = (u32)((u8*)&ip); int v = 0; char c; while ((c = *s++) != 0) { if (c == 46) { ((u8*)(u32)h__)[0] = ((u8*)(u32)h__)[1]; ((u8*)(u32)h__)[1] = ((u8*)(u32)h__)[2]; ((u8*)(u32)h__)[2] = ((u8*)(u32)h__)[3]; ((u8*)(u32)h__)[3] = v; v = 0; } else if (c >= 48 && c <= 57) v = v * 10 + c - 48; } ((u8*)(u32)h__)[0] = ((u8*)(u32)h__)[1]; ((u8*)(u32)h__)[1] = ((u8*)(u32)h__)[2]; ((u8*)(u32)h__)[2] = ((u8*)(u32)h__)[3]; ((u8*)(u32)h__)[3] = v; } return ip; }
// as ._Z10f_00a3f21cPKc 00a3f21c
