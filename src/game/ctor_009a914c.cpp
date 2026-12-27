#include "wkc2.h"
// Stands in for the declarations of the original's headers: their number decides the order of some operands.
template <int N> struct header_decls : header_decls<N - 1> {};
template <> struct header_decls<0> {};
template struct header_decls<1>;
extern "C" void stub_any();
extern "C" void fn_009a52c0(void*);
extern "C" void fn_009a52d8(void*);
extern "C" void fn_00bcd410(void*);
extern "C" void fn_00bcd400(void*);
extern "C" void fn_00bcd3d0(void*);
struct Eb { int a[4]; Eb() { fn_009a52c0(this); } void rel() { fn_009a52d8(this); } ~Eb() { rel(); } };
struct E : Eb { ~E() {} };
struct M { int a[42]; M() { fn_00bcd410(this); } ~M() { fn_00bcd400(this); } void go() { fn_00bcd3d0(this); } };
struct Arr { E e[256]; };
struct D_009a914c { Arr e; char q[16]; M m; int f4280; D_009a914c(); };
D_009a914c::D_009a914c() { f4280 = 0; m.go(); }
struct D_009a95a4 { Arr e; char q[16]; M m; int f4280; D_009a95a4(); };
D_009a95a4::D_009a95a4() { f4280 = 0; m.go(); }
