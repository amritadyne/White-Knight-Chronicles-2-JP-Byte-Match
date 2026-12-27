// 00dea398 00dea688: one instruction too many, in the property loop.
#include "wkc2.h"
#include "wkc2_vmath.h"
struct hkVector4 { vf4 v; hkVector4() {} hkVector4(const hkVector4& o) : v(o.v) {} hkVector4& operator=(const hkVector4& o) { v = o.v; return *this; } void setZero4() { v = (vf4){0.0f,0.0f,0.0f,0.0f}; } };
struct hkThreadMemory; extern __thread hkThreadMemory* hkThreadMemory__s_threadMemory;
extern "C" { void fn_00c8f930(hkThreadMemory*, void*, int, int); void* fn_00c8f588(hkThreadMemory*, int, int); void fn_00c91ca4(const void*); void fn_00c922e8(const void*); }
struct hkBaseObject { virtual ~hkBaseObject() {} };
struct hkReferencedObject : hkBaseObject { u16 size, count; hkReferencedObject() : count(1) {} virtual ~hkReferencedObject() {} void addReference() const { fn_00c91ca4(this); } void removeReference() const { fn_00c922e8(this); } };
template <class T> struct hkArray { T* d; int n; int cap; T& operator[](int i) { return d[i]; } int getSize() const { return n; } hkArray() : d(0), n(0), cap(0x80000000) {} ~hkArray() { if (cap >= 0) fn_00c8f930(hkThreadMemory__s_threadMemory, d, (cap & 0x3fffffff) * sizeof(T), 24); } };
template <class T> struct hkArrayS { T* d; int n; int cap; ~hkArrayS() { if (cap >= 0) fn_00c8f930(hkThreadMemory__s_threadMemory, d, cap * (int)sizeof(T), 24); } };
enum Ty { T0 = 0, T22 = 22, TM = 0x7fffffff }; struct Mod { u16 type; Ty getType() const { return (Ty)type; } bool isMod() const { return getType() > T22; } char z[14]; u16 size; Mod* next; void operator delete(void* p) { fn_00c8f930(hkThreadMemory__s_threadMemory, p, ((Mod*)p)->size, 44); } };
template <class T> struct hkSmallArray { T* d; u16 n; u16 cap; ~hkSmallArray() { if ((short)cap >= 0) fn_00c8f930(hkThreadMemory__s_threadMemory, d, (cap & 0x3fff) * sizeof(T), 24); } };
struct unk_00dea398; extern "C" void fn_00df0110(unk_00dea398*);
struct unk_00dea398 : hkReferencedObject { int z8; hkReferencedObject* p12; Mod* mods; hkReferencedObject *e0, *e1; int z28; hkSmallArray<void*> arr; virtual ~unk_00dea398(); };
unk_00dea398::~unk_00dea398() { fn_00df0110(this); if (e0) e0->removeReference(); if (e1) e1->removeReference(); if (mods) { Mod* p = mods; while (p->getType() > T22) { Mod* o = p; p = p->next; fn_00c8f930(hkThreadMemory__s_threadMemory, o, o->size, 44); } } if (p12) p12->removeReference(); }
