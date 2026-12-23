// hkpCollisionDispatcher::~hkpCollisionDispatcher. Its logic and class layout were read with the help of the public
// Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
#include "wkc2.h"
struct hkThreadMemory; extern __thread hkThreadMemory* hkThreadMemory__s_threadMemory;
extern "C" void* fn_00c8f588(hkThreadMemory*, int, int); extern "C" void fn_00c8f930(hkThreadMemory*, void*, int, int);
extern "C" void fn_00c90708(hkThreadMemory*, void*); extern "C" void fn_00c922e8(const void*);
template <class T> struct hkArray { T* d; int n; int cap; T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; }
  ~hkArray() { if (cap >= 0) fn_00c8f930(hkThreadMemory__s_threadMemory, d, (cap & 0x3fffffff) * sizeof(T), 24); } };
struct hkBaseObject { virtual ~hkBaseObject() {} };
struct hkReferencedObject : hkBaseObject { u16 size, count; hkReferencedObject() { count = 1; } hkReferencedObject(const hkReferencedObject&) { count = 1; } virtual ~hkReferencedObject() {}
  void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* p = (hkReferencedObject*)fn_00c8f588(hkThreadMemory__s_threadMemory, n, 40); p->size = n; return p; }
  void operator delete(void* p) { fn_00c8f930(hkThreadMemory__s_threadMemory, p, ((hkReferencedObject*)p)->size, 40); } void removeReference() const { fn_00c922e8(this); } };
struct hkpContactMgrFactory : hkReferencedObject {}; struct Pr { int a, b; };
struct hkpCollisionDispatcher : hkReferencedObject { int q; hkReferencedObject* mgr[8][8]; char z[7588 - 12 - 256]; hkArray<Pr> list; void* a0; void* a1; void* a2; void* a3; virtual ~hkpCollisionDispatcher(); };
hkpCollisionDispatcher::~hkpCollisionDispatcher() {
  if (a0) { fn_00c90708(hkThreadMemory__s_threadMemory, a0); fn_00c90708(hkThreadMemory__s_threadMemory, a1); fn_00c90708(hkThreadMemory__s_threadMemory, a2); fn_00c90708(hkThreadMemory__s_threadMemory, a3); a0 = 0; a1 = 0; a2 = 0; a3 = 0; }
  for (int i = 0; i < 8; i++) for (int j = 0; j < 8; j++) { if (mgr[i][j]) mgr[i][j]->removeReference(); } }
