extern "C" void stub_any();
#include "wkc2.h"
struct E { const char* nm; int z[4]; };
struct Cl { const char* nm; Cl* pa; int z[2]; E* d; int n; int num() { Cl* c = pa; int r = n; for (; c; c = c->pa) r += c->n; return r; } E& at(int i) { int k = i - num(); for (Cl* c = this; c; c = c->pa) { k += c->n; if (k >= 0) return c->d[k]; } return d[0]; } };
extern "C" int fn_00c8701c(const char*, const char*);
extern "C" E* fn_00c93828(Cl* t, const char* s) { for (int i = 0; i < t->num(); i++) { E& e = t->at(i); if (fn_00c8701c(e.nm, s) == 0) return &e; } return 0; }
// as .fn_00c93828 00c93828
