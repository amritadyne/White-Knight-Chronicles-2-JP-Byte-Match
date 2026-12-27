// hkMemoryResourceContainer::createContainer. Its logic and class layout were read with the help of the public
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
struct Link;
struct hkResourceHandle : hkReferencedObject {
  void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* p = (hkReferencedObject*)fn_00c8f588(hkThreadMemory__s_threadMemory, n, 5); p->size = n; return p; }
  void* operator new(__SIZE_TYPE__, void* p) { return p; }
  void operator delete(void* p) { fn_00c8f930(hkThreadMemory__s_threadMemory, p, ((hkReferencedObject*)p)->size, 5); }
  virtual void r4(); virtual void r5(); virtual void setName(const char*) = 0; virtual void r7(); virtual void r8(); virtual void setObject(void*, const void*) = 0; };
struct hkMemoryResourceHandle : hkResourceHandle { void* obj; const void* cls; bool own; bool f17; int z; hkArray<Link*> links; hkMemoryResourceHandle() { obj = 0; cls = 0; own = false; f17 = false; z = 0; } virtual ~hkMemoryResourceHandle(); virtual void setName(const char*); virtual void setObject(void*, const void*); virtual void r4(); };
struct hkResourceBase : hkReferencedObject { virtual ~hkResourceBase() {} virtual void stats(void*, const void*) const; };
struct hkResourceContainer : hkResourceBase {
  void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* p = (hkReferencedObject*)fn_00c8f588(hkThreadMemory__s_threadMemory, n, 5); p->size = n; return p; }
  void* operator new(__SIZE_TYPE__, void* p) { return p; }
  void operator delete(void* p) { fn_00c8f930(hkThreadMemory__s_threadMemory, p, ((hkReferencedObject*)p)->size, 5); }
  virtual void c3(); };
struct hkMemoryResourceContainer : hkResourceContainer { bool own; char* name; hkMemoryResourceContainer* parent; hkArray<hkResourceHandle*> res; hkArray<hkMemoryResourceContainer*> sub; hkMemoryResourceContainer(const char* n) { name = fn_00c87a30(n); own = true; parent = 0; }
  virtual void c3(); virtual void c4(); virtual void c5(); virtual void c6(); virtual void c7(); virtual void c8(); virtual void c9(); virtual void c10(); virtual void c11(); virtual void c12(); virtual hkMemoryResourceContainer* find(const char*, hkMemoryResourceContainer*); };
extern "C" hkMemoryResourceContainer* fn_00d1354c(hkMemoryResourceContainer* t, const char* name) { hkMemoryResourceContainer* f = t->find(name, 0); if (f) return f; hkMemoryResourceContainer* c = new hkMemoryResourceContainer(name); t->sub.pushBack(c); c->parent = t; return c; }
