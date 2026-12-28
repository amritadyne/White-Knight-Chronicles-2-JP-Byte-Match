#include "wkc2.h"
#define GV_AI __attribute__((always_inline))
inline void* operator new(u32, void* p) throw() { return p; }
template <class T> struct Vec { u32 al; T *f, *l, *e;
 static void construct(T* p, const T& v) { new (p) T(v); }
 u32 size() const { return f == 0 ? 0 : l - f; }
 u32 capacity() const { return f == 0 ? 0 : e - f; }
 GV_AI static void ufilln(T* a, u32 n, const T& v) { for (; 0 < n; --n, ++a) construct(a, v); }
 GV_AI static T* ufill(T* p, u32 n, const T& v) { ufilln(p, n, v); return p + n; }
 struct Cit { T* p; Cit() {} Cit(T* q) { p = q; } Cit& operator+=(int n) { p += n; return *this; } int operator-(const Cit& r) const { return p - r.p; } };
 struct It : Cit { It() {} It(T* q) : Cit(q) {} It& operator+=(int n) { (*(Cit*)this) += n; return *this; } It operator+(int n) const { It t = *this; return t += n; } int operator-(const Cit& r) const { return (*(Cit*)this) - r; } };
 GV_AI It begin() { return It(f); }
 It end() { return It(l); }
 void insert_n(It w, u32 n, const T& v) __asm__("fn_00c303bc");
 GV_AI It insert(It w, const T& v) { u32 o = size() == 0 ? 0 : w - begin(); insert_n(w, 1, v); return begin() + o; }
 void push_back(const T& v) { if (size() < capacity()) l = ufill(l, 1, v); else insert(end(), v); }
};
extern "C" struct C2 { u32 a, b; }; struct D { u16 a, b; }; struct O { u32 z[2]; char o[184]; char* v; }; extern "C" static O* __attribute__((noinline)) stub_005aa354(u32 p0) { O* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } extern "C" { u32 fn_005b0908(C2*); u32 fn_005b05c8(u32); u16 fn_005afd54(void*, u32); int fn_00bc2fc0(const char*, const char*); extern const char g_005ad41c_0[]; int fn_005ad41c(C2* a, int, u32 h) { O* o = stub_005aa354(h); u32 x = fn_005b0908(a++); const char* n = (const char*)fn_005b0908(a); D d; d.a = fn_005afd54(o->o, fn_005b05c8(x)); d.b = 0; if (fn_00bc2fc0(n, "on") == 0) d.b = 2; else if (fn_00bc2fc0(n, "off") == 0) d.b = 1; ((Vec<D>*)(o->v - 16))->push_back(d); return 1; } }