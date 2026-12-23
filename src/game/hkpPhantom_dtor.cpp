// hkpPhantom::~hkpPhantom. Its logic and class layout were read with the help of the public
// Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
#include "wkc2.h"
struct hkThreadMemory; extern __thread hkThreadMemory* hkThreadMemory__s_threadMemory;
extern "C" void* fn_00c8f588(hkThreadMemory*, int, int); extern "C" void fn_00c8f930(hkThreadMemory*, void*, int, int); extern "C" void fn_00c922e8(const void*);
template <class T> struct hkArray { T* d; int n; int cap; hkArray() : d(0), n(0), cap(0x80000000) {} T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; }
  int capacity() const { return cap & 0x3fffffff; }
  ~hkArray() { if (cap >= 0) fn_00c8f930(hkThreadMemory__s_threadMemory, d, capacity() * sizeof(T), 24); }
  hkArray& operator=(const hkArray& o) { int m = o.n; if (capacity() < o.n) { if (cap >= 0) fn_00c8f930(hkThreadMemory__s_threadMemory, d, capacity() * sizeof(T), 24); d = (T*)fn_00c8f588(hkThreadMemory__s_threadMemory, o.n * sizeof(T), 24); cap = o.n | (cap & 0x40000000); } n = o.n; for (int i = 0; i < n; i++) d[i] = o.d[i]; return *this; } };
struct hkBaseObject { virtual ~hkBaseObject() {} };
struct hkReferencedObject : hkBaseObject { u16 size, count; hkReferencedObject() { count = 1; } virtual ~hkReferencedObject() {}
  void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* p = (hkReferencedObject*)fn_00c8f588(hkThreadMemory__s_threadMemory, n, 49); p->size = n; return p; }
  void operator delete(void* p) { fn_00c8f930(hkThreadMemory__s_threadMemory, p, ((hkReferencedObject*)p)->size, 49); } void removeReference() const { fn_00c922e8(this); } };
struct hkpShape : hkReferencedObject {}; struct hkpPhantom; struct Pr { int a, b; }; struct hkpProperty { u32 key; u32 pad; u64 value; };
struct hkpCollidable { const hkpShape* shape; u32 key; const void* motion; const void* parent; s8 off; s8 z[3]; u32 id; s8 t[4]; u32 filterInfo; int zz[12]; hkArray<Pr> entries; int lock; };
struct hkpWorldObject : hkReferencedObject { void* world; u32 user; hkpCollidable collidable; int y[2]; hkArray<hkpProperty> properties; hkReferencedObject* rail;  virtual ~hkpWorldObject() { if (collidable.shape) collidable.shape->removeReference(); if (rail) rail->removeReference(); } };
struct hkpPhantomListener { virtual ~hkpPhantomListener(); virtual void a(); virtual void b(); virtual void c(); virtual void phantomDeleted(hkpPhantom*); };
struct hkpPhantom : hkpWorldObject { hkArray<void*> overlapListeners; hkArray<hkpPhantomListener*> phantomListeners; virtual ~hkpPhantom();  };
hkpPhantom::~hkpPhantom() { hkArray<hkpPhantomListener*>& l = phantomListeners; for (int i = l.n - 1; i >= 0; i--) { if (l[i]) l[i]->phantomDeleted(this); } }
