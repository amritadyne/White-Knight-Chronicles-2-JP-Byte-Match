extern "C" void stub_any();
#include "wkc2.h"
typedef vector float vf;
extern const vf c1 __asm__("lbl_c1"), c2 __asm__("lbl_c2");
struct Ba_00b64940 { int x[2]; Ba_00b64940() __asm__("fn_00b6960c"); virtual void v0(); };
struct De_00b64940 : Ba_00b64940 { char y[224]; vf a; float f; vf b; int n; vf c; bool d; virtual void v0(); De_00b64940(); };
De_00b64940::De_00b64940() { a = c1; d = false; f = 0.7853982f; c = c2; n = 0; b = (vf){0, 0, 0, 0}; }
// as ._ZN11De_00b64940C1Ev 00b64940
