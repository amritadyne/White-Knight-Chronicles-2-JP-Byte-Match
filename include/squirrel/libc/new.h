// The part of <new> Squirrel needs, as the original compiler saw it.
#ifndef NW_
#define NW_
#include "stddef.h"
inline void* operator new(size_t,void*p) throw() {return p;} void operator delete(void*,void*) throw();
#endif
