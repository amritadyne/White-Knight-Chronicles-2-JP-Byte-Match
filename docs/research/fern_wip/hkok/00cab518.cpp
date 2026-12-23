extern "C" void stub_any();
#include "wkc2_lock.h"
struct T : HkLock { u32 w; };
extern "C" u32 fn_00cab518(T* t) { t->lock(); return t->w; }
// as .fn_00cab518 00cab518
