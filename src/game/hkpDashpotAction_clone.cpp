// hkpDashpotAction::clone. Its logic and class layout were read with the help of the public
// Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
#include "wkc2.h"
#include <altivec.h>
extern "C" { void* fn_00c8f588(void*, int, int); void fn_00c8f930(void*, void*, int, int); void fn_00c922e8(void*); void fn_00c86620(void*, int); char* fn_00c87a30(const char*); int fn_00c8701c(const char*, const char*); void fn_00c90708(void*, void*); }
extern __thread void* hkThreadMemory__s_threadMemory;
struct hkBaseObject { virtual ~hkBaseObject() {} virtual void first(); };
struct hkReferencedObject : hkBaseObject { u16 size; u16 count; hkReferencedObject() { count = 1; } virtual ~hkReferencedObject() {} virtual void stats(void*, const void*) const; void removeReference() const { fn_00c922e8((void*)this); } };
template <class T> struct hkArray { T* d; int n; int cap; hkArray() : d(0), n(0), cap(0x80000000) {}
  T& operator[](int i) { return d[i]; }
  void pushBack(const T& t) { if (n == (cap & 0x3fffffff)) fn_00c86620(this, sizeof(T)); d[n++] = t; }
  ~hkArray() { if (cap >= 0) fn_00c8f930(hkThreadMemory__s_threadMemory, d, (cap & 0x3fffffff) * sizeof(T), 24); } };
struct V { __vector float q; };
struct hkpEntity;
struct hkpAction : hkReferencedObject {
  void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* p = (hkReferencedObject*)fn_00c8f588(hkThreadMemory__s_threadMemory, n, 42); p->size = n; return p; }
  void* operator new(__SIZE_TYPE__, void* p) { return p; }
  void operator delete(void* p) { fn_00c8f930(hkThreadMemory__s_threadMemory, p, ((hkReferencedObject*)p)->size, 42); }
  void* world; void* island; u32 user; const char* name; virtual void a0(); virtual hkpAction* clone(const hkArray<hkpEntity*>&, const hkArray<hkpEntity*>&) const; };
struct hkpBinaryAction : hkpAction { hkpEntity* a; hkpEntity* b; hkpBinaryAction(hkpEntity* a, hkpEntity* b, u32 u); virtual void b0(); };
struct hkpDashpotAction : hkpBinaryAction { V p[2]; float strength, damping; V imp; hkpDashpotAction(hkpEntity* a, hkpEntity* b, u32 u) : hkpBinaryAction(a, b, u) { __vector float z = {0, 0, 0, 0}; p[0].q = z; p[1].q = z; strength = 1000.0f; damping = 0.1f; } virtual void s0(); };
extern "C" hkpAction* fn_00f2694c(const hkpDashpotAction* t, const hkArray<hkpEntity*>& e, const hkArray<hkpEntity*>& ph) {
  if (e.n != 2) return 0;
  if (ph.n != 0) return 0;
  hkpEntity* a = e.d[0]; hkpEntity* b = e.d[1]; hkpDashpotAction* c = new hkpDashpotAction(a, b, t->user);
  c->p[0] = t->p[0]; c->p[1] = t->p[1]; c->strength = t->strength; c->damping = t->damping; c->imp = t->imp;
  return c;
}
