#include "wkc2.h"
static char pad_0094f76c[16]; extern "C" void* stub_pad_0094f76c() { return pad_0094f76c; } static char padd_0094f76c[336] = {1}; extern "C" void* stub_padd_0094f76c() { return padd_0094f76c; } extern "C" { u32 fn_00bc93c0(); u32 fn_00bcc3c0(); }
extern "C" {
extern "C" u32* fn_0094f76c() { static u32 v[20] = {1, 2, 3, 4, fn_00bc93c0(), 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, fn_00bcc3c0(), 5}; return v; }
}
