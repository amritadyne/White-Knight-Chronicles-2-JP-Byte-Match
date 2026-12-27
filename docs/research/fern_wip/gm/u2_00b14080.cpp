#include "wkc2.h"
struct Rd { virtual void v0(); virtual void v4(); virtual void v8(); virtual bool v12(int); virtual void v16(); virtual void v20(); virtual int v24(); virtual void v28(); virtual void v32(); virtual void v36(); virtual void v40(); virtual void v44(); virtual void v48(); virtual void v52(); virtual const char* v56(); };
struct Nd { void* m_0; u32 m_4; }; struct Da; extern "C" { u32 fn_00b22bbc(void*, const char*); void fn_00b13ec4(Da*, Rd*, Nd*); }
void f(Da* p, Rd* r, Nd* n) { n->m_4 = fn_00b22bbc(n->m_0, r->v56()); r->v16(); while (r->v12(0)) { if (r->v24() == 12) fn_00b13ec4(p, r, n); } r->v20(); }
// as ._Z1fP2DaP2RdP2Nd 00b14080
