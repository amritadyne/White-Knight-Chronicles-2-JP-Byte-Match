#include "wkc2.h"
struct Ob { char z[21]; char m_21[17]; char m_38[32]; char m_70[32]; }; struct Qq { char z[148]; void* m_148; }; extern "C" { extern int g_01534a5c_[]; }
struct Vt { int z[11]; int (*m_44)(void*, int, int, int, Ob*, Ob*, int, const char*, u32); }; extern "C" { extern const Vt g_0135441c_; }
static int __attribute__((noinline)) stub_00a43938(char*, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static Qq* __attribute__((noinline)) stub_00a59cc8(void*) { Qq* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
int f(Ob* o, u32 b, void* c, void* x) { if (!o) { bad: return -21; } if (stub_00a43938(o->m_38, 32) == 32) goto bad; if (stub_00a43938(o->m_70, 32) == 32) goto bad; Qq* q = stub_00a59cc8(x); if (!q) return -27; if (q->m_148) return -26; q->m_148 = c; if (g_01534a5c_[0] == 1) return -24; return g_0135441c_.m_44(x, 1, 7, 102, o, o, 0, o->m_21, b); }
// as ._Z1fP2ObjPvS1_ 00a57f30
