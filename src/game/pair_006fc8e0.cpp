#include "wkc2.h"
struct R { u16 z; short k; }; struct S { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual R* z(); char p[1384]; u16 a; char q[304]; u16 b; char r[36]; u16 c; };
extern "C" {
extern "C" int fn_006fc8e0(S* s) {  u32 r_;  int k = s->z()->k; if (k == 0) { if (s->a) { r_ = 0; goto out_; } if (s->b) { r_ = 1; goto out_; } if (s->c) { r_ = 2; goto out_; } { r_ = -1; goto out_; } } if (k == 1) { if (!s->a) { r_ = 2; goto out_; } if (!s->b) { r_ = 2; goto out_; } { r_ = 1; goto out_; } } if (k != 2) { r_ = -1; goto out_; } r_ = 2; out_: return r_;  }
}
