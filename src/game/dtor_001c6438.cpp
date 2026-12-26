#include "wkc2.h"
// Stands in for the declarations of the original's headers: their number decides the order of some operands.
template <int N> struct header_decls : header_decls<N - 1> {};
template <> struct header_decls<0> {};
template struct header_decls<2>;
extern "C" void stub_any();
extern "C" void fn_00032f00(void*);
extern "C" u32 fn_00bc5ab0(void*);
extern "C" void fn_00bed17c(void*);
extern "C" void fn_00bed130(void*);
#include "wkc2_ref.h"
struct Hb { void* x; }; struct Ho { char p[20]; RefBlock<2>* r; };
struct Hd { Ho** p; void free() { if (p) { fn_00032f00(*p); p = 0; } } ~Hd() { free(); } };
static inline char* at(RefItem& i) { return (char*)(*(int*)i.a.p + i.k); }
struct Cb { char q[12]; virtual ~Cb() __asm__("fn_00032ff0"); virtual void k(); };
struct Rec { u16 off, x; u8 n; char z[13]; Ref<2>* refs() { return (Ref<2>*)((char*)this + off); } Ref<2>& ref(int j) { return ((Ref<2>*)((char*)this + off))[j]; } };
struct D_001c6438 : Cb { Hd a, b; u16 off; Rec* rec(u32 i) { return (Rec*)((char*)this + off) + i; } virtual ~D_001c6438(); virtual void k(); void* gt() { RefBlock<2>* r = (*a.p)->r; return r ? at(r->e[0]) : 0; } };
D_001c6438::~D_001c6438() { Rec* q = rec(0); for (u32 i = 0; i < fn_00bc5ab0(gt()); i++) { Rec* r = q + i; u16 o = r->off; for (int j = 0; (u8)j < r->n * 2; j++) ((Ref<2>*)((char*)r + o))[j].free(); } fn_00bed17c(&a); fn_00bed130(&b); }
