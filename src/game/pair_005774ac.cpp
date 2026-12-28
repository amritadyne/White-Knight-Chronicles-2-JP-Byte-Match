#include "wkc2.h"
struct Q { char p[52]; u16 t[32]; }; struct S { Q* q; };
extern "C" {
extern "C" void fn_005774ac(S* s, u16* d, int n) { Q* q = s->q; for (int i = 0; i != n; i++) { if (i == 32) break; d[i] = q->t[i]; } }
}
