#include "wkc2_ref.h"

struct S3 { u32 a, b, c; };
extern "C" void fn_0002b8ec(S3, void*, int);
extern "C" void fn_00bc6d70(void*);
struct M1 { ~M1() __asm__("fn_0002e4bc"); char p[48]; };
struct M2 { ~M2() __asm__("fn_0002d748"); int x; };
struct O { char q[12]; M1 a; M2 b; ~O() { fn_00bc6d70(this); } };
void f_(void* t, S3 s, O* o) throw() { o->~O(); fn_0002b8ec(s, t, 0); }
// as ._Z2f_Pv2S3P1O 00c26244
