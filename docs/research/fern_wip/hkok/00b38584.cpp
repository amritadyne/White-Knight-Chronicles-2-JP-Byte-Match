extern "C" void stub_any();
#include "wkc2.h"
struct Ln { int a, b; char x[32]; bool c; char y[31]; bool d; char z[7]; bool e; Ln() : a(0), b(0), c(0), d(0), e(0) {} };
struct Tn { bool a, b; int y; Ln l; Tn(); };
Tn::Tn() { a = 0; b = 0; }
// as ._ZN2TnC1Ev 00b38584
