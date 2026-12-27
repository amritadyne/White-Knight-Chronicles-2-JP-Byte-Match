#include "wkc2_ref.h"
extern "C" void fn_00032f00(u32);
struct P_00208dd8 { u32* p;  void free() { if (p) { fn_00032f00(*p); p = 0; } } P_00208dd8() { p = 0; } ~P_00208dd8() { free(); } };
extern "C" void fn_00bf44cc(void*);
struct Z_00208dd8 { ~Z_00208dd8() {} }; struct D_00208dd8 { P_00208dd8 a; int n; int m; P_00208dd8 b; ~D_00208dd8(); };
D_00208dd8::~D_00208dd8() { fn_00bf44cc(&a); n = 0; }
