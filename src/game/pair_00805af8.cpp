#include "wkc2.h"
struct H { char p[4404]; u8 k; }; struct S { char p[11412]; H* h; }; struct R { char p[420]; float f; }; extern "C" { R* fn_00073a50(S*); R* fn_00073970(S*); R* fn_000739a8(S*); }
extern "C" {
extern "C" float fn_00805af8(S* s) { R* r; switch (s->h->k) { case 1: r = fn_000739a8(s); break; case 2: r = fn_00073970(s); break; case 0: r = fn_00073a50(s); break; default: r = fn_00073a50(s); } if (!r) return 0.0f; return r->f + 2.0f; }
}
