#include "wkc2.h"
extern "C" void stub_any();
#include "wkc2_ref.h"
struct Nd { u32 key; Ref<2> a; Ref<1> b, c; Nd* next; };
extern "C" void fn_002d3bfc(Nd** t, u32 k, Ref<2>& a, Ref<1>& b, Ref<1>& c) { for (Nd* n = *t; n; n = n->next) if (n->key == k) { a = n->a; b = n->b; c = n->c; } }
