#include "wkc2.h"
struct H { u32 z[2]; u32 on; }; struct V { virtual ~V(); }; struct S { char p[32]; V* v; H* h; void* c; void* d; char q[112]; void* e; }; extern "C" { void* fn_00096b70(); void fn_00bc3a20(void*); void fn_00bc3c70(void*, H*); void fn_00bc3a10(void*); void fn_00bc3a40(void*); }
extern "C" {
extern "C" void fn_0009af28(S* s) { fn_00bc3a20(fn_00096b70()); if (s->h->on) fn_00bc3c70(fn_00096b70(), s->h); fn_00bc3a10(s->h); fn_00bc3a10(s->e); if (s->d) fn_00bc3a10(s->d); fn_00bc3a10(s->c); fn_00bc3a40(fn_00096b70()); delete s->v; }
}
