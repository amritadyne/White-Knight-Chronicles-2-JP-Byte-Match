#include "wkc2.h"
extern "C" void stub_any();
struct Rt { int a, b; ~Rt(); }; extern "C" void fn_000ee688();
#include "wkc2_ref.h"
extern "C" Rt fn_00bfe980(void*, void*, void*, Ref<1>*, void*, int);
extern "C" Rt fn_00bfe588(void*, void*, void*, Ref<1>*, void*, int);
extern "C" Rt fn_00bfdaec(void*, void*, void*, Ref<1>*, void*, int);
extern "C" Rt fn_001f536c(void* a, void* b, void* c) { Ref<1> r; return fn_00bfe980(a, b, c, &r, (void*)fn_000ee688, 0); }
extern "C" Rt fn_001f54b0(void* a, void* b, void* c) { Ref<1> r; return fn_00bfe588(a, b, c, &r, (void*)fn_000ee688, 0); }
extern "C" Rt fn_001f55f4(void* a, void* b, void* c) { Ref<1> r; return fn_00bfdaec(a, b, c, &r, (void*)fn_000ee688, 0); }
