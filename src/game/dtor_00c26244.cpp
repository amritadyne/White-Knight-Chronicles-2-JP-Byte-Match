#include "wkc2_ref.h"

struct S3_00c26244 { u32 a, b, c; };
extern "C" void fn_0002b8ec(S3_00c26244, void*, int);
extern "C" void fn_00bc6d70(void*);
struct M1_00c26244 { ~M1_00c26244() __asm__("fn_0002e4bc"); char p[48]; };
struct M2_00c26244 { ~M2_00c26244() __asm__("fn_0002d748"); int x; };
struct O_00c26244 { char q[12]; M1_00c26244 a; M2_00c26244 b; ~O_00c26244() { fn_00bc6d70(this); } };
void f_(void* t, S3_00c26244 s, O_00c26244* o) throw() { o->~O_00c26244(); fn_0002b8ec(s, t, 0); }
// as ._Z2f_Pv11S3_00c26244P10O_00c26244 00c26244
