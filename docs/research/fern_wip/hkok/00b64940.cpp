extern "C" void stub_any();
#include "wkc2.h"
typedef vector float vf;
extern const vf c1 __asm__("lbl_c1"), c2 __asm__("lbl_c2");
struct Ba { int x[2]; Ba() __asm__("fn_00b6960c"); virtual void v0(); };
struct De : Ba { char y[224]; vf a; float f; vf b; int n; vf c; bool d; virtual void v0(); De(); };
De::De() { a = c1; d = false; f = 1.0f; c = c2; n = 0; b = (vf){0, 0, 0, 0}; }
// as ._ZN2DeC1Ev 00b64940
