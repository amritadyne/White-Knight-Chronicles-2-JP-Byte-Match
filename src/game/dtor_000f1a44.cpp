#include "wkc2_ref.h"

struct RefI2_000f1a44 { int k; char** a; };
static inline char* dat(RefBlock<1>* p) { RefI2_000f1a44* i = (RefI2_000f1a44*)p->e; return *i->a + i->k; }
struct O_000f1a44 { O_000f1a44() __asm__("fn_00bc4840"); ~O_000f1a44() __asm__("fn_00bc4870"); int p[16]; };
extern "C" { u32 fn_00bc4850(O_000f1a44*); RefBlock<1>* fn_00bdf1e8(void*, u32); void fn_00bc4860(void*, u32, O_000f1a44*); }
struct Rk_000f1a44 { RefBlock<1>* p; Rk_000f1a44(RefBlock<1>* q) : p(q) { if (p) p->addref(); } void free() { if (p) { if (p->release() == 0) delete p; p = 0; } } ~Rk_000f1a44() { free(); } };
extern "C" Rk_000f1a44 fn_000f1a44(void*, void*, void* h) { O_000f1a44 o; u32 n = fn_00bc4850(&o); RefBlock<1>* q; Rk_000f1a44 r(q = fn_00bdf1e8(h, n)); fn_00bc4860(dat(q), n, &o); return r; }
// as .fn_000f1a44 000f1a44
