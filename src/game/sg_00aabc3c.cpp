#include "wkc2.h"
extern "C" { int strcmp(const char*, const char*) __asm__("fn_00bc97a0"); char* strcpy(char*, const char*) __asm__("fn_00bc87a0"); unsigned long strlen(const char*) __asm__("fn_00bc8710"); char* strrchr(const char*, int) __asm__("fn_00bcb6a0"); int sprintf(char*, const char*, ...) __asm__("fn_00bc8890"); }
struct Dy_00aabc3c { char z[28]; char m_28[256]; char m_284[256]; }; extern "C" {  void fn_00ab515c(char*, const char*, int); void fn_00ab53a8(char*, const char*, int); }
extern "C" { static Dy_00aabc3c* __attribute__((noinline)) stub_00aabb8c(int, const char*) { Dy_00aabc3c* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
void f_00aabc3c(int d, const char* s) { Dy_00aabc3c* p = stub_00aabb8c(d, "SetDeviceMountName"); if (p) { fn_00ab515c(p->m_28, "", 256); if (*s && *s != '/') fn_00ab53a8(p->m_28, "/", 256); fn_00ab53a8(p->m_28, s, 256); int n = strlen(p->m_284); if (n > 1) { char* e = p->m_284 + n - 1; if (*e == '/') *e = 0; } } }
// as ._Z10f_00aabc3ciPKc 00aabc3c
