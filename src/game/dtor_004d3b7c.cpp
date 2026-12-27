#include "wkc2.h"
void operator delete(void* p) throw() __asm__("fn_01056574");

struct O_004d3b7c { ~O_004d3b7c() __asm__("fn_00c28dac"); int a; };
struct Bs_004d3b7c { virtual ~Bs_004d3b7c() __asm__("fn_004c65fc"); char p[44]; };
struct D_004d3b7c : Bs_004d3b7c { O_004d3b7c* o; virtual ~D_004d3b7c(); };
D_004d3b7c::~D_004d3b7c() { delete o; }
// as ._ZN10D_004d3b7cD0Ev 004d3b7c
