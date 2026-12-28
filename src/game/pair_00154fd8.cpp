#include "wkc2.h"
extern "C" { int fn_01057a08(int); int fn_0105a668(const char*); u32 fn_00bc2f00(const char*); } struct C13 { char c0; char c1; char c2; char c3; char c4; char c5; char c6; char c7; char c8; char c9; char c10; char c11; char c12; void cp(const C13* o) { c0 = o->c0; c1 = o->c1; c2 = o->c2; c3 = o->c3; c4 = o->c4; c5 = o->c5; c6 = o->c6; c7 = o->c7; c8 = o->c8; c9 = o->c9; c10 = o->c10; c11 = o->c11; c12 = o->c12; } };
extern "C" {
extern "C" int fn_00154fd8(char* s) { fn_01057a08(55); int r = fn_0105a668(s); if (r == 0) { ((C13*)(s + fn_00bc2f00(s)))->cp((const C13*)"/REWARDS.XML"); } return r; }
}
