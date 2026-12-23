// Constructor of a shape with a child shape and its transform (C1 and C2).
#include "wkc2.h"
#include "wkc2_vmath.h"
struct hkVector4 { vf4 v; hkVector4() {} hkVector4(const hkVector4& o) : v(o.v) {} hkVector4& operator=(const hkVector4& o) { v = o.v; return *this; } void setZero4() { v = (vf4){0.0f,0.0f,0.0f,0.0f}; } };
struct hkThreadMemory; extern __thread hkThreadMemory* hkThreadMemory__s_threadMemory;
extern "C" { void fn_00c8f930(hkThreadMemory*, void*, int, int); void* fn_00c8f588(hkThreadMemory*, int, int); void fn_00c91ca4(const void*); void fn_00c922e8(const void*); }
struct hkBaseObject { virtual ~hkBaseObject() {} };
struct hkReferencedObject : hkBaseObject { u16 size, count; hkReferencedObject() : count(1) {} virtual ~hkReferencedObject() {} void addReference() const { fn_00c91ca4(this); } void removeReference() const { fn_00c922e8(this); } };
template <class T> struct hkArray { T* d; int n; int cap; hkArray() : d(0), n(0), cap(0x80000000) {} ~hkArray() { if (cap >= 0) fn_00c8f930(hkThreadMemory__s_threadMemory, d, (cap & 0x3fffffff) * sizeof(T), 24); } };
template <class T> struct hkArrayS { T* d; int n; int cap; ~hkArrayS() { if (cap >= 0) fn_00c8f930(hkThreadMemory__s_threadMemory, d, cap * (int)sizeof(T), 24); } };
extern "C" { void fn_00c8ac04(void*, const void*); }
struct hkTransform { hkVector4 c0, c1, c2, c3; hkTransform() {} hkTransform& operator=(const hkTransform& o) { const hkVector4* q = &o.c0; hkVector4* p = &c0; p[0] = q[0]; p[1] = q[1]; p[2] = q[2]; p[3] = q[3]; return *this; } }; struct Quat { hkVector4 v; void set(const void* r) { fn_00c8ac04(this, r); } };
struct Shape : hkReferencedObject { u32 userData; int type; Shape(int t) : userData(0), type(t) {} virtual ~Shape(); };
struct Cont { const hkReferencedObject* c; Cont(const hkReferencedObject* s) : c(s) { c->addReference(); } virtual ~Cont(); };
struct unk_00de7744 : Shape { Cont child; Quat rot; hkTransform tr; unk_00de7744(const hkReferencedObject* s, const hkTransform& t); virtual ~unk_00de7744(); };
unk_00de7744::unk_00de7744(const hkReferencedObject* s, const hkTransform& t) : Shape(15), child(s) { tr = t; rot.set(&tr); }
