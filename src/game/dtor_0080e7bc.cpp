#include "wkc2_ref.h"

extern "C" void fn_000bf800(void*);
extern "C" void fn_000368d4(void*, int);
struct Bs_0080e7bc { virtual ~Bs_0080e7bc() __asm__("fn_000bf80c"); };
struct M_0080e7bc : Bs_0080e7bc { virtual ~M_0080e7bc() { fn_000bf800(this); } char p[268]; };
struct N_0080e7bc { ~N_0080e7bc() __asm__("fn_0004694c"); char x[4008]; };
struct E_0080e7bc { ~E_0080e7bc() { fn_000368d4(this, 1); } char x[28]; };
struct D_0080e7bc { M_0080e7bc m; N_0080e7bc n; E_0080e7bc e[3]; ~D_0080e7bc(); };
D_0080e7bc::~D_0080e7bc() {}
// as ._ZN10D_0080e7bcD1Ev 0080e7bc
