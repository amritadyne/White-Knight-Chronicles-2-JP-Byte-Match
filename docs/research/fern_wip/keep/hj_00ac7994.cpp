#include "wkc2.h"
extern "C" { int strcmp(const char*, const char*) __asm__("fn_00bc97a0"); char* strcpy(char*, const char*) __asm__("fn_00bc87a0"); unsigned long strlen(const char*) __asm__("fn_00bc8710"); char* strrchr(const char*, int) __asm__("fn_00bcb6a0"); int sprintf(char*, const char*, ...) __asm__("fn_00bc8890"); }
extern "C" char* strncpy(char*, const char*, unsigned long) __asm__("fn_00bc8af0");
u32 f(char* d, const char* s, u32 n) { u32 l = strlen(d) + 1; if (l < n) { char* q = strncpy(d + l - 1, s, n - l); q[n - l] = 0; } return l + strlen(s) - 1; }
// as ._Z1fPcPKcj 00ac7994
