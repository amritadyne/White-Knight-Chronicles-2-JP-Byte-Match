// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
typedef unsigned int u32;
typedef vector float V4;
struct Fl_00e01540 { int f; };
template <class T_00e01540> struct Ar_00e01540 { T_00e01540* d; int n; int c; Ar_00e01540() : d(0), n(0), c(0x80000000) {} };
struct A1_00e01540 : Ar_00e01540<int> { A1_00e01540() {} };
struct A2_00e01540 : A1_00e01540 { A2_00e01540() {} };
struct A3_00e01540 { Ar_00e01540<int> q; };
struct A4_00e01540 { Ar_00e01540<int> q; A4_00e01540() {} };
struct A5_00e01540 { int* d; int n; int c; A5_00e01540(int* p, int x, int y) : d(p), n(x), c(y) {} A5_00e01540() : d(0), n(0), c(0x80000000) {} };
struct A6_00e01540 : A5_00e01540 { A6_00e01540() : A5_00e01540(0, 0, 0x80000000) {} };
struct A7_00e01540 { int* d; int n; int c; A7_00e01540() { init(); } void init() { d = 0; n = 0; c = 0x80000000; } };
struct A8_00e01540 { int* d; int n; int c; A8_00e01540() { d = 0; n = 0; c = 0x80000000; } };

struct WO_00e01540 { static void* operator new(__SIZE_TYPE__, void* q) { return q; } virtual ~WO_00e01540(); int z[33]; WO_00e01540(Fl_00e01540) __asm__("fn_00e1fdfc"); };
struct Ph_00e01540 : WO_00e01540 { Ar_00e01540<int> a; A6_00e01540 b; Ph_00e01540(Fl_00e01540 f) : WO_00e01540(f) {} virtual ~Ph_00e01540(); };
struct SP_00e01540 : Ph_00e01540 {  int y[44]; SP_00e01540(Fl_00e01540 f) : Ph_00e01540(f) {} virtual ~SP_00e01540(); };
struct Sm_00e01540 : SP_00e01540 { Ar_00e01540<int> c; Sm_00e01540(Fl_00e01540 f) : SP_00e01540(f) {} virtual ~Sm_00e01540(); };
void f_00e01540(void* p, Fl_00e01540 f) { new (p) Sm_00e01540(f); }
// as ._Z10f_00e01540Pv11Fl_00e01540 00e01540
