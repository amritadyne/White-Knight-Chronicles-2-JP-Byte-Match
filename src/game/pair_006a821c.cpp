#include "wkc2.h"
struct S1 { }; typedef void (S1::*MF)(); struct S2 : S1 { char p[376]; u32 a376; MF f; int st; }; extern "C" { void fn_0004afa4(S2*, float); float fn_0004df8c(S2*, u32, int); }
extern "C" {
extern "C" void fn_006a821c(S2* s, float t) { if (({ bool c_ = s->f; c_; })) { (s->*(s->f))(); fn_0004afa4(s, t); if (s->st == 1) if (fn_0004df8c(s, s->a376, 1) <= 0.0f) s->st = 2; } }
}
