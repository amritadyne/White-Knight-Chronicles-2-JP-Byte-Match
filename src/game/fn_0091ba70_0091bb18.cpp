#include "wkc2.h"
extern "C" void stub_any();
extern "C" void __attribute__((noinline)) stub_0091b5c4(void* p) { stub_any(); }
typedef void* __attribute__((may_alias)) vptr;
extern "C" int fn_00bc8af0(void*, const void*, int);
extern char vt_0135dbe0[];
#define AI __attribute__((always_inline))
extern char vt_0091bb18[];
struct A_0091bb18 { vptr vp; char name[31]; u8 z; char p[100]; u8 f136; char q[3]; u32 f140; int f144; char r[4]; u32 f152; char s[1224]; bool f1380; char u[128]; bool f1509; };
struct A2_0091bb18 { vptr vp; char name[31]; u8 z; char p[100]; u8 f136; char q[3]; u32 f140; int f144; char r[4]; float f152; char s[1224]; bool f1380; char u[128]; u8 f1509; };
static inline A2_0091bb18* tp(A_0091bb18* p) { return (A2_0091bb18*)p; }
struct Cb_0091bb18 { AI Cb_0091bb18(A_0091bb18* a) { a->vp = vt_0135dbe0; tp(a)->vp = vt_0091bb18; fn_00bc8af0(a->name, "CMenu_GeoramaEdit_Development", 32); } AI ~Cb_0091bb18() { FIELD(void*, this, 0) = vt_0135dbe0; } };
struct Cu_0091bb18 : Cb_0091bb18 { static void* operator new(__SIZE_TYPE__, void* p) { return p; } AI Cu_0091bb18(A_0091bb18* a) : Cb_0091bb18(a) {
a->z = 0;
tp(a)->f136 = 0;
a->f144 = -1;
tp(a)->f140 = 150;
a->f152 = 0;
stub_0091b5c4((void*)this);
a->f1380 = 0;
a->f1509 = 0;
} };
extern "C" void fn_0091bb18(A_0091bb18* a) { new ((void*)a) Cu_0091bb18(a); }
