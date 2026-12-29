#include "wkc2.h"
extern "C" float fn_00bc5eb0(float, float);
extern "C" float fn_00bc38d0(float, float);
extern "C" float fn_00bc65c0(float, float);
struct N { float* k0; float k4, k8, k12, k16, k20, k24; u8 k28, k29, k30; N* k32; N* next; }; struct S { char p[10240]; N* fre; N* head; int cnt; };
extern "C" void fn_00524c10(S* s, float f) { N* p = s->head; N* prev = 0; while (p) { if (p->k12 < p->k16) { if (prev) prev->next = p->next; else s->head = p->next; p->k32 = s->fre; s->fre = p; p = p->next; s->cnt++; } else { p->k16 += f; p->k20 += f; float r = !p->k30 ? fn_00bc5eb0(p->k20 / p->k24, 1.0f) : fn_00bc38d0(1.0f - p->k20 / p->k24, 0.0f); if (!p->k29) *p->k0 = p->k4 + r * (p->k8 - p->k4); if (p->k20 >= p->k24) { p->k20 = fn_00bc65c0(p->k20, p->k24); p->k30 = !p->k30; } prev = p; p = p->next; } } }
