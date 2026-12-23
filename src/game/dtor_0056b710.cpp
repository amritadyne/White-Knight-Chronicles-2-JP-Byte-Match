extern "C" void stub_any();
#include "wkc2_ref.h"

struct X_0056b710 { void* a; void* b; u16 k; X_0056b710() __asm__("fn_00556538"); ~X_0056b710() __asm__("fn_00556554"); };
extern "C" u8 fn_0055b318(X_0056b710*);
struct Xi_0056b710 : X_0056b710 { Xi_0056b710(void* a_, void* b_, u16 k_) { a = a_; b = b_; k = k_; } };
extern "C" { u8 fn_00570700(void*, u32); u16 fn_00570738(void*, u32); }
extern "C" int fn_0056b710(void* a, void* b, X_0056b710* o, int n) { int c = 0; for (s64 i = 0; i != 40; i++) { u32 h = i; if (fn_00570700(b, i) == 2 && fn_00570738(b, i)) { if (n == c) { X_0056b710 x; x.b = b; x.k = h; x.a = a; *o = x; fn_0055b318(&x); return 1; } c++; } } return 0; }
// as .fn_0056b710 0056b710
