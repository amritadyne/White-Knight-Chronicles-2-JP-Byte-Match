extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct RO { u16 size; s16 refs; RO():refs(1){} virtual ~RO(); };
struct I { virtual void iv(); };
struct NN : RO, I { NN() {} virtual ~NN(); virtual void iv(); virtual void w0(); virtual void w1(); virtual void w2(); };
struct T { I* m[8][8]; NN n; T(); };
T::T() { for (int i = 0; i < 8; i++) for (int j = 0; j < 8; j++) m[i][j] = &n; }
// as ._ZN1TC1Ev 00fdc588
