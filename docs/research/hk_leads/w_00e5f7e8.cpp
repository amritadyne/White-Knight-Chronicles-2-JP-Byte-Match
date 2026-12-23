// 00e5f7e8 00e5f918: 45%: the loop counters step too early.
#include "wkc2.h"
#include "wkc2_vmath.h"
struct hkVector4 { vf4 v; hkVector4() {} hkVector4(const hkVector4& o) : v(o.v) {} hkVector4& operator=(const hkVector4& o) { v = o.v; return *this; } void setZero4() { v = (vf4){0.0f,0.0f,0.0f,0.0f}; } };
struct hkThreadMemory; extern __thread hkThreadMemory* hkThreadMemory__s_threadMemory;
extern "C" { void fn_00c8f930(hkThreadMemory*, void*, int, int); void* fn_00c8f588(hkThreadMemory*, int, int); void fn_00c91ca4(const void*); void fn_00c922e8(const void*); }
struct hkBaseObject { virtual ~hkBaseObject() {} };
struct hkReferencedObject : hkBaseObject { u16 size, count; hkReferencedObject() : count(1) {} virtual ~hkReferencedObject() {} void addReference() const { fn_00c91ca4(this); } void removeReference() const { fn_00c922e8(this); } };
template <class T> struct hkArray { T* d; int n; int cap; T& operator[](int i) { return d[i]; } int getSize() const { return n; } hkArray() : d(0), n(0), cap(0x80000000) {} ~hkArray() { if (cap >= 0) fn_00c8f930(hkThreadMemory__s_threadMemory, d, (cap & 0x3fffffff) * sizeof(T), 24); } };
template <class T> struct hkArrayS { T* d; int n; int cap; ~hkArrayS() { if (cap >= 0) fn_00c8f930(hkThreadMemory__s_threadMemory, d, cap * (int)sizeof(T), 24); } };
struct E { hkVector4 v[4]; hkReferencedObject *a, *b, *c; int z; void rel() { if (a) a->removeReference(); if (b) b->removeReference(); if (c) c->removeReference(); }}; static inline void rel(hkReferencedObject* p) { if (p) p->removeReference(); }
struct Mid : hkReferencedObject { char z[16]; virtual ~Mid() {} };
struct unk_00e5f7e8 : Mid { hkArray<E> arr; virtual ~unk_00e5f7e8(); };
static inline void relAll(hkArray<E>& a) { for (int i = 0; i < a.n; i++) { rel(a[i].a); rel(a[i].b); rel(a[i].c); } }
unk_00e5f7e8::~unk_00e5f7e8() { relAll(arr); }
