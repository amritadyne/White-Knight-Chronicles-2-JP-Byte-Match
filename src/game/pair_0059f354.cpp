#include "wkc2.h"
template<class T> struct IL { u32 v; IL() {} IL(T* p) : v((u32)p) {} operator T*() const { return (T*)v; } T* operator->() const { return (T*)v; } void operator=(T* p) { v = (u32)p; } T* operator++() { v += sizeof(T); return (T*)v; } T* operator++(int) { u32 o = v; v += sizeof(T); return (T*)o; } void operator+=(int n) { v += n * sizeof(T); } };
struct D { u8 off; char p[25]; short a, b; }; struct S { D* d; }; extern "C" { float fn_005a2b20(float); float fn_00bc7a80(float); } extern "C" static u32  __attribute__((noinline)) stub_0059a0f4(S* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" int fn_0059f354(S* s, int k) { D* d = s->d; if (d->off) return 0; switch (stub_0059a0f4(s)) { case 0x75fbc9cd: { float a = (float)d->a; return (int)fn_00bc7a80((float)k * fn_005a2b20((float)d->b) + a); } case (int)0xb279fd56: return d->a; } return 0; }
}
