#include "wkc2.h"
static inline bool id(bool b) { return b; }
extern "C" struct S { char k; }; struct T { u8* s; }; extern "C" u32 fn_0059a34c(T* t) { return !id(*t->s != 0) ? 5 : 0; }
