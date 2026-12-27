#include "wkc2.h"
struct E { u32 id[2]; char n[56]; int nul() const { return !id[1] && !id[0]; } }; struct S { E e[20]; E* at(u32 i) { return &e[i]; } }; extern "C" int fn_01057da8(const char*, const char*);
extern "C" E* fn_0012a864(S* s, const char* n) { for (int i = 0; i < 20; i++) { E* e = s->at(i); if (!e->nul() && !fn_01057da8(e->n, n)) return e; } return 0; }
