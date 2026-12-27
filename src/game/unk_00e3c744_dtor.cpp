// Destructor of a class with three arrays (D1 and D2).
#include "wkc2.h"
#include "wkc2_vmath.h"
struct hkVector4 { vf4 v; hkVector4() {} hkVector4(const hkVector4& o) : v(o.v) {} hkVector4& operator=(const hkVector4& o) { v = o.v; return *this; } void setZero4() { v = (vf4){0.0f,0.0f,0.0f,0.0f}; } };
struct hkThreadMemory; extern __thread hkThreadMemory* hkThreadMemory__s_threadMemory;
extern "C" { void fn_00c8f930(hkThreadMemory*, void*, int, int); void* fn_00c8f588(hkThreadMemory*, int, int); void fn_00c91ca4(const void*); void fn_00c922e8(const void*); }
struct hkBaseObject { virtual ~hkBaseObject() {} };
struct hkReferencedObject : hkBaseObject { u16 size, count; hkReferencedObject() : count(1) {} virtual ~hkReferencedObject() {} void addReference() const { fn_00c91ca4(this); } void removeReference() const { fn_00c922e8(this); } };
template <class T> struct hkArray { T* d; int n; int cap; hkArray() : d(0), n(0), cap(0x80000000) {} ~hkArray() { if (cap >= 0) fn_00c8f930(hkThreadMemory__s_threadMemory, d, (cap & 0x3fffffff) * sizeof(T), 24); } };
template <class T> struct hkArrayS { T* d; int n; int cap; ~hkArrayS() { if (cap >= 0) fn_00c8f930(hkThreadMemory__s_threadMemory, d, cap * (int)sizeof(T), 24); } };
struct P { int a, b, c, d, e; }; struct V { int a[4]; };
struct unk_00e3c744 { hkArray<P> a; int z; hkArray<P> b; hkArray<V> c; ~unk_00e3c744(); };
unk_00e3c744::~unk_00e3c744() {}
