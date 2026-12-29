#include "wkc2.h"
struct Ob { char p[16]; void* k16; }; struct Hd { u32* p; u32 o; Ob* g() { return (Ob*)(*p + o); } }; struct LI { Hd* a; int n; }; struct S { char p[16]; LI l; }; extern "C" { void* fn_00bcc0e0(void*); void* fn_00bcbe10(void*); u16 fn_00bcbda0(void*); const char* fn_00bcbe20(void*, u16); int fn_00bc97a0(const char*, const char*); }
extern "C" int fn_0093ab08(S* s, const char* nm) { int i; LI* l = &s->l; for (i = 0; i < l->n; i++) { void* z = fn_00bcbe10(fn_00bcc0e0(l->a[i].g()->k16)); if (!fn_00bc97a0(fn_00bcbe20(z, fn_00bcbda0(l->a[i].g()->k16)), nm)) break; } return i; }
