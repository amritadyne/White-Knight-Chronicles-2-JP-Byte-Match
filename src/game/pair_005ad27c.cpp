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
 void insert_n(It w, u32 n, const T& v) __asm__("fn_00c2fec0");
 GV_AI It insert(It w, const T& v) { u32 o = size() == 0 ? 0 : w - begin(); insert_n(w, 1, v); return begin() + o; }
 void push_back(const T& v) { if (size() < capacity()) l = ufill(l, 1, v); else insert(end(), v); }
};
extern "C" struct C2 { u32 a, b; }; struct D { u16 a, b; }; struct Z { u32 z[5]; Vec<D>* w; u32 y; }; struct E { u32 a, b; char c[228]; Z* q; }; extern "C" static E* __attribute__((noinline,pure)) stub_005aa354(u32 p0) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } extern "C" { const char* fn_005b0908(C2*); u32 fn_005b05c8(const char*); u16 fn_005afd54(char*, u32); u32 fn_005afd48(char*, u32); u32 fn_005afc08(char*); u32 fn_005afc18(char*); u32 fn_005afc20(char*); u8 fn_005b0884(C2*); float fn_005b08cc(C2*); u32 fn_005afd60(char*, u32); int fn_00bc2fc0(const char*, const char*); int fn_005ad27c(C2* a, int, u32 h) { E* e = stub_005aa354(h); Vec<D>* w = (e->q - 1)->w; D d; __builtin_memset(&d, 0, 4); const char* p = fn_005b0908(a++); const char* q = fn_005b0908(a); d.a = fn_005afd54(e->c, fn_005b05c8(p)); d.b = 0; if (fn_00bc2fc0(q, "on") == 0) d.b = 2; else if (fn_00bc2fc0(q, "off") == 0) d.b = 1; (w - 1)->push_back(d); return 1; } }