#include "wkc2.h"
struct Ob_00a57f30 { char z[21]; char m_21[17]; char m_38[32]; char m_70[32]; }; struct Qq_00a57f30 { char z[148]; void* m_148; }; extern "C" { extern int g_01534a5c_[]; }
struct Vt_00a57f30 { int z[11]; int (*m_44)(void*, int, int, int, Ob_00a57f30*, Ob_00a57f30*, int, const char*, u32); }; extern "C" { extern const Vt_00a57f30 g_0135441c_; }
extern "C" int  fn_00a43938(char*, int);
extern "C" Qq_00a57f30*  fn_00a59cc8(void*);
int f_00a57f30(Ob_00a57f30* o, u32 b, void* c, void* x) { if (!o) { bad: return -21; } if (fn_00a43938(o->m_38, 32) == 32) goto bad; if (fn_00a43938(o->m_70, 32) == 32) goto bad; Qq_00a57f30* q = fn_00a59cc8(x); if (!q) return -27; if (q->m_148) return -26; q->m_148 = c; if (g_01534a5c_[0] == 1) return -24; return g_0135441c_.m_44(x, 1, 7, 102, o, o, 0, o->m_21, b); }
// as ._Z10f_00a57f30P11Ob_00a57f30jPvS1_ 00a57f30
