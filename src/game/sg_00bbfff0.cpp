#include "wkc2.h"
typedef u16 T; extern "C" T* fn_00bbfff0(T* d, const T* s, u32 n) { T* d2 = d; if (d > s && d < s + n) { d2 += n; const T* q = s + n; while (n--) *--d2 = *--q; } else { while (n--) *d2++ = *s++; } return d; }
// as .fn_00bbfff0 00bbfff0
