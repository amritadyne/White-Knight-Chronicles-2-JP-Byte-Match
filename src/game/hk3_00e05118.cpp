// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
typedef unsigned int u32;
typedef vector float V4;
struct Fl_00e05118 { int f; };
template <class T_00e05118> struct Ar_00e05118 { T_00e05118* d; int n; int c; Ar_00e05118() : d(0), n(0), c(0x80000000) {} };
struct A1_00e05118 : Ar_00e05118<int> { A1_00e05118() {} };
struct A2_00e05118 : A1_00e05118 { A2_00e05118() {} };
struct A3_00e05118 { Ar_00e05118<int> q; };
struct A4_00e05118 { Ar_00e05118<int> q; A4_00e05118() {} };
struct A5_00e05118 { int* d; int n; int c; A5_00e05118(int* p, int x, int y) : d(p), n(x), c(y) {} A5_00e05118() : d(0), n(0), c(0x80000000) {} };
struct A6_00e05118 : A5_00e05118 { A6_00e05118() : A5_00e05118(0, 0, 0x80000000) {} };
struct A7_00e05118 { int* d; int n; int c; A7_00e05118() { init(); } void init() { d = 0; n = 0; c = 0x80000000; } };
struct A8_00e05118 { int* d; int n; int c; A8_00e05118() { d = 0; n = 0; c = 0x80000000; } };

struct WO_00e05118 { static void* operator new(__SIZE_TYPE__, void* q) { return q; } virtual ~WO_00e05118(); int z[33]; WO_00e05118(Fl_00e05118) __asm__("fn_00e1fdfc"); };
struct Ph_00e05118 : WO_00e05118 { Ar_00e05118<int> a; A6_00e05118 b; Ph_00e05118(Fl_00e05118 f) : WO_00e05118(f) {} virtual ~Ph_00e05118(); };
struct SP_00e05118 : Ph_00e05118 {  int y[44]; SP_00e05118(Fl_00e05118 f) : Ph_00e05118(f) {} virtual ~SP_00e05118(); };
struct Sm_00e05118 : SP_00e05118 { Ar_00e05118<int> c; Sm_00e05118(Fl_00e05118 f) : SP_00e05118(f) {} virtual ~Sm_00e05118(); };
void f_00e05118(void* p, Fl_00e05118 f) { new (p) Sm_00e05118(f); }
// as ._Z10f_00e05118Pv11Fl_00e05118 00e05118
