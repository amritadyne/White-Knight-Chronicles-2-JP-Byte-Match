// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
typedef unsigned int u32;
typedef vector float V4;
struct Fl { int f; };
template <class T> struct Ar { T* d; int n; int c; Ar() : d(0), n(0), c(0x80000000) {} };
struct A1 : Ar<int> { A1() {} };
struct A2 : A1 { A2() {} };
struct A3 { Ar<int> q; };
struct A4 { Ar<int> q; A4() {} };
struct A5 { int* d; int n; int c; A5(int* p, int x, int y) : d(p), n(x), c(y) {} A5() : d(0), n(0), c(0x80000000) {} };
struct A6 : A5 { A6() : A5(0, 0, 0x80000000) {} };
struct A7 { int* d; int n; int c; A7() { init(); } void init() { d = 0; n = 0; c = 0x80000000; } };
struct A8 { int* d; int n; int c; A8() { d = 0; n = 0; c = 0x80000000; } };

struct WO { static void* operator new(__SIZE_TYPE__, void* q) { return q; } virtual ~WO(); int z[33]; WO(Fl) __asm__("fn_00e1fdfc"); };
struct Ph : WO { Ar<int> a; A6 b; Ph(Fl f) : WO(f) {} virtual ~Ph(); };
struct SP : Ph {  int y[44]; SP(Fl f) : Ph(f) {} virtual ~SP(); };
struct Sm : SP { Ar<int> c; Sm(Fl f) : SP(f) {} virtual ~Sm(); };
void f(void* p, Fl f) { new (p) Sm(f); }
// as ._Z1fPv2Fl 00e01540
