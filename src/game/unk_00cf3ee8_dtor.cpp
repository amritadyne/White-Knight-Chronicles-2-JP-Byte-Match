// Destructor of a class with a map of owned objects and an array (D1 and D2).
#include "wkc2.h"
#include "wkc2_vmath.h"
struct hkVector4 { vf4 v; hkVector4() {} hkVector4(const hkVector4& o) : v(o.v) {} hkVector4& operator=(const hkVector4& o) { v = o.v; return *this; } void setZero4() { v = (vf4){0.0f,0.0f,0.0f,0.0f}; } };
struct hkThreadMemory; extern __thread hkThreadMemory* hkThreadMemory__s_threadMemory;
extern "C" { void fn_00c8f930(hkThreadMemory*, void*, int, int); void* fn_00c8f588(hkThreadMemory*, int, int); void fn_00c91ca4(const void*); void fn_00c922e8(const void*); }
struct hkBaseObject { virtual ~hkBaseObject() {} };
struct hkReferencedObject : hkBaseObject { u16 size, count; hkReferencedObject() : count(1) {} virtual ~hkReferencedObject() {} void addReference() const { fn_00c91ca4(this); } void removeReference() const { fn_00c922e8(this); } };
template <class T> struct hkArray { T* d; int n; int cap; T& operator[](int i) { return d[i]; } int getSize() const { return n; } hkArray() : d(0), n(0), cap(0x80000000) {} ~hkArray() { if (cap >= 0) fn_00c8f930(hkThreadMemory__s_threadMemory, d, (cap & 0x3fffffff) * sizeof(T), 24); } };
template <class T> struct hkArrayS { T* d; int n; int cap; ~hkArrayS() { if (cap >= 0) fn_00c8f930(hkThreadMemory__s_threadMemory, d, cap * (int)sizeof(T), 24); } };
struct RetB { char v; RetB(const RetB&); ~RetB() {} }; typedef struct Dummy* It; struct Map; extern "C" { It fn_01056aa4(const Map*); void* fn_01056ab4(const Map*, It); It fn_01056ac4(const Map*, It); RetB fn_01056ad4(const Map*, It); void fn_01056b04(Map*); void fn_01056ae4(Map*); void fn_00c9151c(void*); }
struct Map { int a, b, c; ~Map() { fn_01056ae4(this); } };
struct unk_00cf3ee8 : hkReferencedObject { hkArray<void*> arr; Map map; virtual ~unk_00cf3ee8(); };
unk_00cf3ee8::~unk_00cf3ee8() { for (It i = fn_01056aa4(&map); fn_01056ad4(&map, i).v; i = fn_01056ac4(&map, i)) fn_00c9151c(fn_01056ab4(&map, i)); fn_01056b04(&map); }
