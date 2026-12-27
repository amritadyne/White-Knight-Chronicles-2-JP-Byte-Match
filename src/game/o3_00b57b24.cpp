extern "C" void stub_any();
#include "wkc2.h"
struct Hh_00b57b24 { char x[92]; char* p; }; extern "C" int fn_00b78c4c(Hh_00b57b24*, u32); extern "C" int fn_00b835f8(char*);
struct T_00b57b24 { int a; Hh_00b57b24* h; };
void f_00b57b24(T_00b57b24* t, float r, float g, float b, float a) { Hh_00b57b24* h = t->h; fn_00b78c4c(h, (u8)(a * 255.0f) << 24 | (u8)(r * 255.0f) << 16 | (u8)(g * 255.0f) << 8 | (u8)(b * 255.0f)); fn_00b835f8(h->p + 24); }
// as ._Z10f_00b57b24P10T_00b57b24ffff 00b57b24
