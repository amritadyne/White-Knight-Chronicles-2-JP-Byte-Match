struct R {  int a; u32 b; u32 c; }; struct T { int x[4];  void* n1; int n2; int z[4]; char* b;  int cap;  u32 cur; char* al(s8 n) { char* r = 0; u32 q = n + cur; if (cap > q) { r = b + cur; cur = q; } return r; } };
extern "C" { static __attribute__((noinline)) u32 fn_00b63da8(void* p) { __asm__ volatile ("" : : "r"(p) : "memory"); return 0; } }
void f(T* t, void* s, u32 b, u32 c) { R* r = (R*)t->al(12); r->a = fn_00b63da8(s); r->b = b; r->c = c; t->n2++; }
