#include "wkc2.h"
struct O { char p[5368]; u16 n; void dec() { if (n) n--; } }; extern "C" { extern struct G { char p[124]; O* o; }* g_004bfc80_0; void fn_00bc7610(O*, void*); }
extern "C" {
extern "C" void fn_004bfc80(void* a) { O* o = g_004bfc80_0->o; if (o) { if (o->n) o->n--; fn_00bc7610(o, a); } }
}
