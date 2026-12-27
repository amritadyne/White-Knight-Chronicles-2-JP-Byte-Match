extern "C" void stub_any();
#include "wkc2.h"
struct E_00c93828 { const char* nm; int z[4]; };
struct Cl_00c93828 { const char* nm; Cl_00c93828* pa; int z[2]; E_00c93828* d; int n; int num() { Cl_00c93828* c = pa; int r = n; for (; c; c = c->pa) r += c->n; return r; } E_00c93828& at(int i) { int k = i - num(); for (Cl_00c93828* c = this; c; c = c->pa) { k += c->n; if (k >= 0) return c->d[k]; } return d[0]; } };
extern "C" int fn_00c8701c(const char*, const char*);
extern "C" E_00c93828* fn_00c93828(Cl_00c93828* t, const char* s) { for (int i = 0; i < t->num(); i++) { E_00c93828& e = t->at(i); if (fn_00c8701c(e.nm, s) == 0) return &e; } return 0; }
// as .fn_00c93828 00c93828
