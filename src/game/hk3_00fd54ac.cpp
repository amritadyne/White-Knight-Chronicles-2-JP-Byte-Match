// Constructor of an array with a free list in it (C1 and C2).
#include "wkc2.h"
#include "wkc2_vmath.h"
struct hkVector4_00fd54ac { vf4 v; void setZero4() { v = (vf4){0.0f,0.0f,0.0f,0.0f}; } float& operator()(int i) { return ((float*)this)[i]; } };
struct hkBaseObject_00fd54ac { virtual ~hkBaseObject_00fd54ac() {} };
struct hkReferencedObject_00fd54ac : hkBaseObject_00fd54ac { u16 size, count; hkReferencedObject_00fd54ac() : count(1) {} virtual ~hkReferencedObject_00fd54ac() {} };
extern "C" { void fn_010571c4(void*, int, int); extern void* hkT; }
template <class T_00fd54ac> static inline T_00fd54ac max2(T_00fd54ac a, T_00fd54ac b) { return a > b ? a : b; }
struct Node_00fd54ac { int next, n, z; }; template <class T_00fd54ac> struct hkArray_00fd54ac { T_00fd54ac* d; int n; int cap; hkArray_00fd54ac() : d(0), n(0), cap(0x80000000) {} int getCapacity() const { return cap & 0x3fffffff; } void reserve(int k) { if (getCapacity() < k) { int m = getCapacity() * 2; if (k < m) k = m; fn_010571c4(this, k, sizeof(T_00fd54ac)); } } void setSize(int k) { reserve(k); n = k; } };
struct unk_00fd54ac_00fd54ac { hkArray_00fd54ac<double> a; void i(int k); };
static inline void setS(hkArray_00fd54ac<double>& a, int k) { a.reserve(k); a.n = k; }
void unk_00fd54ac_00fd54ac::i(int k0) { int m = max2(k0, 2); hkArray_00fd54ac<double>& q = a; q.setSize(m); int* p = (int*)q.d; p[1] = 0; p[0] = 0x7fffffff; ((int*)q.d)[0] = 0x7fffffff; ((int*)q.d)[2] = 0x7fffffff; }
// as ._ZN21unk_00fd54ac_00fd54ac1iEi 00fd54ac
