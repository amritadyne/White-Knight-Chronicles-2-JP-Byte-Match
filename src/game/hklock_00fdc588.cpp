extern "C" void stub_any();
#include "wkc2.h"
template <class T_00fdc588> struct Ar_00fdc588 { T_00fdc588* d; int n; int cap; T_00fdc588& operator[](int i) { return d[i]; } };
struct RO_00fdc588 { u16 size; s16 refs; RO_00fdc588():refs(1){} virtual ~RO_00fdc588(); };
struct I_00fdc588 { virtual void iv(); };
struct NN_00fdc588 : RO_00fdc588, I_00fdc588 { NN_00fdc588() {} virtual ~NN_00fdc588(); virtual void iv(); virtual void w0(); virtual void w1(); virtual void w2(); };
struct T_00fdc588 { I_00fdc588* m[8][8]; NN_00fdc588 n; T_00fdc588(); };
T_00fdc588::T_00fdc588() { for (int i = 0; i < 8; i++) for (int j = 0; j < 8; j++) m[i][j] = &n; }
// as ._ZN10T_00fdc588C1Ev 00fdc588
