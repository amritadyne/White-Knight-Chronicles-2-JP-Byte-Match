// hkpEntity::~hkpEntity. Its logic and class layout were read with the help of the public
// Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
#include "wkc2.h"
struct hkFreeNode { hkFreeNode* next; }; struct hkFreeList { hkFreeNode* head; int n; void put(hkFreeNode* p) { n++; p->next = head; head = p; } };
struct hkThreadMemory; extern "C" void fn_00c8e590(hkThreadMemory*, int, void*, int);
struct hkThreadMemory { char z[36]; int limit; hkFreeList lists[17]; void deallocateRow(void* p, int row, int cl) { if (lists[row].n < limit) { hkFreeList* l = &lists[row]; l->put((hkFreeNode*)p); } else fn_00c8e590(this, row, p, cl); } }; extern __thread hkThreadMemory* hkThreadMemory__s_threadMemory;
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
template <class T> struct hkSmallArray { T* d; u16 n; u16 cap; T& operator[](int i) { return d[i]; } int capacity() const { return cap & 0x3fff; } ~hkSmallArray() { if ((cap & 0x8000) == 0) fn_00c8f930(hkThreadMemory__s_threadMemory, d, capacity() * sizeof(T), 24); }
  int indexOf(const T& x) const { for (int i = 0; i < n; i++) if (d[i] == x) return i; return -1; } };
struct hkpMotion : hkReferencedObject { char z[280]; virtual ~hkpMotion(); };
struct hkpMaxSizeMotion : hkpMotion { virtual ~hkpMaxSizeMotion() {} };
struct hkpContactListener { virtual ~hkpContactListener(); }; struct hkpActivationListener; struct hkpAction; struct hkpConstraintInstance;
struct hkpLimitContactImpulseUtil : hkReferencedObject, hkpContactListener { int q; virtual ~hkpLimitContactImpulseUtil(); };
struct hkpEntityExtendedListeners { hkSmallArray<void*> a; hkSmallArray<void*> b; void operator delete(void* p) { hkThreadMemory__s_threadMemory->deallocateRow(p, 1, 4); } };
struct hkLocalFramePtr { const hkReferencedObject* p; ~hkLocalFramePtr() { if (p) p->removeReference(); p = 0; } };
struct hkpConstraintInternal { int z[12]; }; struct hkpEntity;
extern "C" void fn_00dfbed8(hkpEntity&);
struct hkpEntity : hkpWorldObject { float mat[3]; hkpLimitContactImpulseUtil* limitUtil; float dm; void* bb; int solver; u32 idx; hkSmallArray<hkpConstraintInternal> master; hkArray<hkpConstraintInstance*> slave; hkArray<u8> runtime; int st; u16 cc[4]; hkReferencedObject* spu; int w; hkpEntityExtendedListeners* ext; hkpMaxSizeMotion motion; hkSmallArray<hkpContactListener*> contactListeners; hkSmallArray<hkpAction*> actions; hkLocalFramePtr frame;
  void removeContactListener(hkpContactListener* l) { int i = contactListeners.indexOf(l); contactListeners[i] = 0; } virtual ~hkpEntity(); void operator delete(void* p) { fn_00c8f930(hkThreadMemory__s_threadMemory, p, ((hkReferencedObject*)p)->size, 45); } };
hkpEntity::~hkpEntity() { hkpLimitContactImpulseUtil* u = limitUtil; if (u) { removeContactListener(u); delete u; limitUtil = 0; } fn_00dfbed8(*this); if (spu) spu->removeReference(); delete ext; }
