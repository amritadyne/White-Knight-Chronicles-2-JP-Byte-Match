#include "wkc2.h"
static char pad_000f91fc[4];
extern "C" { static char* __attribute__((used)) stub_anchor_000f91fc() { return pad_000f91fc; } }
struct E { char p[128]; u16 h; u8 b; };
static E es[4];
extern "C" E* fn_000f91fc(int i) { return es[i].b ? &es[i] : 0; }
