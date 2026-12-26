#include "wkc2.h"
extern "C" void stub_any();
#include "wkc2_ref.h"
struct Lo { virtual void v0(); virtual void v1(); int n; int release() { ref_dec(&n); return ref_get(&n); } };
struct Vh { Lo* p; void free() { if (p) { if (p->release() == 0) p->v1(); p = 0; } } ~Vh() { free(); } };
struct D_000c7564 { RefArr a; char p[16]; RefArr b; Res c; char q[40]; Vh d; Ref<1> e, f, g; ~D_000c7564(); };
D_000c7564::~D_000c7564() { }
struct D_000c79c4 { RefArr a; char p[16]; RefArr b; Res c; char q[40]; Vh d; Ref<1> e, f, g; ~D_000c79c4(); };
D_000c79c4::~D_000c79c4() { }
