// Destructor of a buffered worker object: its own buffer, then the base's thread handle.
#include "wkc2.h"
extern "C" { void fn_010565d4(void*); void fn_010591e8(void*); void fn_010593e8(void*); void fn_010593a8(void*); }
void operator delete(void* p) throw() __asm__("fn_01056574");
struct Q0 { virtual void k(); virtual ~Q0() { } };
struct R0 : Q0 { virtual ~R0() { } };
struct R : R0 { virtual ~R() { } };
struct B : R { char c[10620]; char m[1348]; void* run; void* th; char* buf; int q[2]; bool on; void lk() { fn_010591e8(m); } bool isRun() const { return run != 0; } void jn() { if (run) fn_010591e8(m); } void cl() { if (th) { fn_010593e8(th); fn_010593a8(th); th = 0; } } static void de(void* p) { fn_010593e8(p); } static void dl(void*& p) { if (p) { fn_010593e8(p); fn_010593a8(p); p = 0; } } void* get() const { return th; } static void dp(void*& p) { if (p) { de(p); fn_010593a8(p); p = 0; } } void stop() { on = false; if (run) fn_010591e8(m); if (th) { fn_010593e8(th); fn_010593a8(th); th = 0; } } void st2() { stop(); } virtual ~B() { on = false; if (run) fn_010591e8(m); if (th) { fn_010593e8(th); fn_010593a8(th); th = 0; } } };
struct obj_00bd48d4 : B { virtual ~obj_00bd48d4(); };
obj_00bd48d4::~obj_00bd48d4() { if (buf) { fn_010565d4(buf); buf = 0; } }
