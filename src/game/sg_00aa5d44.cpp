#include "wkc2.h"
extern "C" { int strcmp(const char*, const char*) __asm__("fn_00bc97a0"); char* strcpy(char*, const char*) __asm__("fn_00bc87a0"); unsigned long strlen(const char*) __asm__("fn_00bc8710"); char* strrchr(const char*, int) __asm__("fn_00bcb6a0"); int sprintf(char*, const char*, ...) __asm__("fn_00bc8890"); }
typedef __builtin_va_list va_list; extern "C" int fn_01056944(char*, const char*, va_list) throw();
extern "C" { static __attribute__((noinline)) void stub_00aa5b28(const char*, ...) { __asm__ volatile ("" : : : "memory"); } }
void f_00aa5d44(const char* p, const char* s, int n, const char* m, ...) { const char* e = strrchr(s, '/'); if (e) s = e + 1; char c[1024]; sprintf(c, "%s %s(%d) : %s", p, s, n, m); char b[1024]; va_list v; __builtin_va_start(v, m); fn_01056944(b, c, v); stub_00aa5b28(b); }
// as ._Z10f_00aa5d44PKcS0_iS0_z 00aa5d44
