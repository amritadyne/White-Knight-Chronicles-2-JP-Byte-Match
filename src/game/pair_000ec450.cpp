#include "wkc2.h"
template<class T> struct IP { u32 v; operator T*() const { return (T*)v; } T* operator->() const { return (T*)v; } void operator=(T* p) { v = (u32)p; } T* operator++() { v += sizeof(T); return (T*)v; } T* operator++(int) { u32 o = v; v += sizeof(T); return (T*)o; } void operator+=(int n) { v += n * sizeof(T); } };
struct Q; struct S { IP<Q> h; u32 z; Q* q; char p[60]; int n; }; extern "C" { void fn_000e9958(S*, int); void fn_000e98e4(S*); } struct L { IP<S> s; L(S* t) { s = t; fn_000e9958(s, 0); } ~L() { fn_000e98e4(s); } };
extern "C" {
extern "C" void fn_000ec450(S* s, Q** r) { if (s->h != 0) { L l(s); if (s->n > 0) *r = s->q; else *r = 0; return; } *r = 0; }
}
