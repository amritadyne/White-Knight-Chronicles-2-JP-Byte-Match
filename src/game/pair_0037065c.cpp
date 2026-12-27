#include "wkc2.h"
struct F { float h; F& operator=(const F& o) { h = o.h; return *this; } }; struct T { u32 a; u16 b, c; u8 d, e; u16 f; u32 g; float h; T& operator=(const T& o) { d = o.d; a = o.a; b = o.b; c = o.c; e = o.e; f = o.f; g = o.g; h = o.h; return *this; } };
extern "C" void fn_0037065c(T* s, T t) { *s = t; }
