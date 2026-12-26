#include "wkc2.h"
extern "C" { void fn_00bcdc40(void*) throw(); void fn_01056974(void*) throw(); void fn_00bc8190(void*); }
struct Ba { u8 x; virtual ~Ba() {} };
struct De : Ba { void* p; int y[2]; int n; void operator delete(void* p) { fn_00bc8190(p); } virtual ~De(); };
De::~De() { if (n > 0) fn_00bcdc40(p); else if (n < 0 && p) fn_01056974(p); }
// as ._ZN2DeD0Ev 00c64960
