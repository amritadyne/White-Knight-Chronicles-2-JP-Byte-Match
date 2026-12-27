#include "wkc2.h"
class hkFinishLoadedObjectFlag { public: int m_finishing; };
inline void* operator new(unsigned int, void* p) { return p; }
struct hkTypeInfo { const char* a; void (*b)(void*, int); void (*c)(void*); const void* v; hkTypeInfo(const char* n, void (*f)(void*, int), void (*g)(void*), const void* t) : a(n), b(f), c(g), v(t) {} };
struct Bo { Bo(int) {} Bo(hkFinishLoadedObjectFlag) {} virtual void k(); };
extern "C" { void fin(void* p, int f); void cln(void* p); }
static inline const void* gv() { Bo b(0); return *(void**)&b; }
extern const hkTypeInfo TI_00c916b8; const hkTypeInfo TI_00c916b8("hkBaseObject", fin, cln, gv());
struct Node { void* (*m_0)(); Node* m_4; void** m_8; Node(void** b, void* (*a)()) { m_0 = a; m_8 = b; m_4 = head; head = this; } static Node* head; }; extern struct T_* g_inst; struct T_* crt(); Node g_node((void**)&g_inst, (void*(*)())crt);
// as ._Z41__static_initialization_and_destruction_0ii 00c916b8
