extern "C" char* fn_00bcdd30(const char*, int);
extern "C" void fn_00bc8580(void*, const void*, u32);
extern "C" { static __attribute__((noinline)) void* fn_00ac8bac(const char* a0) { void* r; stub_any(); __asm__("" : "=r"(r) : "r"(a0)); return r; } }
void* f(const char* s, const char** o, int c) { const char* p = fn_00bcdd30(s, c); int n = p - s; if (p == 0) return 0; if (o) *o = p + 1; char* b = (char*)__builtin_alloca(n + 1); fn_00bc8580(b, s, n); b[n] = 0; return fn_00ac8bac(b); }