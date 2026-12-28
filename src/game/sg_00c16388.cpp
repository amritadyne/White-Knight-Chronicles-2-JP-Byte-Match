// Destructor of an object with eight strings.
#include "wkc2.h"
void operator delete(void* p) throw() __asm__("fn_01056574");
struct Al { char c; void de(char* p, u32) { operator delete(p); } };
struct St { Al al; union { char b[16]; char* p; } u; u32 n, r; char* my() { return 16 <= r ? u.p : u.b; } void eos(u32 k) { my()[n = k] = char(); } ~St() { if (16 <= r) operator delete(u.p); r = 15; eos(0); } };
struct strs_00c16388 { St a, b, c, d, e, f; char p[152]; St g, h; ~strs_00c16388(); };
strs_00c16388::~strs_00c16388() { }
