extern "C" void stub_any();
#include "wkc2.h"
struct E_00c93628 { const char* nm; int z[5]; };
struct Cl_00c93628 { const char* nm; Cl_00c93628* pa; int z[4]; E_00c93628* d; int n; int num() { Cl_00c93628* c = pa; int r = n; for (; c; c = c->pa) r += c->n; return r; } E_00c93628& at(int i) { int k = i - num(); for (Cl_00c93628* c = this; c; c = c->pa) { k += c->n; if (k >= 0) return c->d[k]; } return d[0]; } };
extern "C" int fn_00c8701c(const char*, const char*);
extern "C" int fn_00c93628(Cl_00c93628* t, const char* s) { for (int i = 0; i < t->num(); i++) { if (fn_00c8701c(t->at(i).nm, s) == 0) return i; } return -1; }
// as .fn_00c93628 00c93628
