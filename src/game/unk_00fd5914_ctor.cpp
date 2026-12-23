// Constructor of an array with a free list in it (C1 and C2).
#include "wkc2.h"
#include "wkc2_vmath.h"
struct hkVector4 { vf4 v; void setZero4() { v = (vf4){0.0f,0.0f,0.0f,0.0f}; } float& operator()(int i) { return ((float*)this)[i]; } };
struct hkBaseObject { virtual ~hkBaseObject() {} };
struct hkReferencedObject : hkBaseObject { u16 size, count; hkReferencedObject() : count(1) {} virtual ~hkReferencedObject() {} };
extern "C" { void fn_010571c4(void*, int, int); extern void* hkT; }
template <class T> static inline T max2(T a, T b) { return a > b ? a : b; }
struct Node { int next, n, z; }; template <class T> struct hkArray { T* d; int n; int cap; hkArray() : d(0), n(0), cap(0x80000000) {} int getCapacity() const { return cap & 0x3fffffff; } void reserve(int k) { if (getCapacity() < k) { int m = getCapacity() * 2; if (k < m) k = m; fn_010571c4(this, k, sizeof(T)); } } void setSize(int k) { reserve(k); n = k; } };
struct unk_00fd5914 { hkArray<double> a; int free; int zz[3]; hkArray<int> b; unk_00fd5914(int k); };
unk_00fd5914::unk_00fd5914(int k) : free(-1) { hkArray<double>& q = a; k = max2(k, 2); q.setSize(k); int* p = (int*)q.d; p[1] = 0; p[0] = 0x7fffffff; ((int*)q.d)[0] = 0x7fffffff; ((int*)q.d)[2] = 0x7fffffff; }
