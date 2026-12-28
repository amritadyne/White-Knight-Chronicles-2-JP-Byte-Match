// flags: -O2
#include "wkc2.h"
extern "C" { int strcmp(const char*, const char*) __asm__("fn_00bc97a0"); char* strcpy(char*, const char*) __asm__("fn_00bc87a0"); unsigned long strlen(const char*) __asm__("fn_00bc8710"); char* strrchr(const char*, int) __asm__("fn_00bcb6a0"); int sprintf(char*, const char*, ...) __asm__("fn_00bc8890"); }
extern "C" int fn_00bcdd80(const char*, const char*, u32);
const char* f(const char* h, const char* s, u32 n) { unsigned long long h__ = (u32)h; const char* zz0_ = ((const char*)(u32)h__); const char c = *s; u32 l = strlen(s); if (__builtin_expect(c == 0, 0)) return zz0_; for (; l < n; h++) { char d = *h; n--; if (__builtin_expect(d == 0, 0)) return 0; if (__builtin_expect(c == d, 0)) if (fn_00bcdd80(h, s, l) == 0) return h; } return 0; }
// as ._Z1fPKcS0_j 00ac78c0
