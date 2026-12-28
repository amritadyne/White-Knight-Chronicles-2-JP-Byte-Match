// flags: -O3 -fno-strict-aliasing -fno-exceptions
#include "wkc2.h"
struct hkBool { char m_bool; hkBool(bool b) : m_bool(b) {} operator bool() const { return m_bool != 0; } };
extern "C" { u32 fn_00fcdc58(void*, const void*); hkBool fn_00fcd73c(void*, u32); void* fn_00fcd690(void*, u32, void*); void fn_00fce0c8(void*, const void*, void*); }
void* f_00fce338(void* t, const void* k, void* d) { u32 i = fn_00fcdc58(t, k); if (fn_00fcd73c(t, i)) return fn_00fcd690(t, i, d); fn_00fce0c8(t, k, d); return d; }
