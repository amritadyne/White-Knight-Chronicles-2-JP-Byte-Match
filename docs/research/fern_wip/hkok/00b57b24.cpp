extern "C" void stub_any();
#include "wkc2.h"
struct Hh { char x[92]; char* p; }; extern "C" int fn_00b78c4c(Hh*, u32); extern "C" int fn_00b835f8(char*);
struct T { int a; Hh* h; };
void f(T* t, float r, float g, float b, float a) { Hh* h = t->h; fn_00b78c4c(h, (u8)(a * 255.0f) << 24 | (u8)(r * 255.0f) << 16 | (u8)(g * 255.0f) << 8 | (u8)(b * 255.0f)); fn_00b835f8(h->p + 24); }
// as ._Z1fP1Tffff 00b57b24
