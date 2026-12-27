// hkpShapeCollectionAgent::updateShapeCollectionFilter. Its logic and class layout were read with the help of the public
// Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
#include "wkc2.h"
struct hkThreadMemory; extern __thread hkThreadMemory* hkThreadMemory__s_threadMemory;
extern "C" void* fn_00c8f588(hkThreadMemory*, int, int); extern "C" void fn_00c8f930(hkThreadMemory*, void*, int, int);
extern "C" void fn_00c90708(hkThreadMemory*, void*); extern "C" void fn_00c922e8(const void*);
template <class T> struct hkArray { T* d; int n; int cap; T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; }
  ~hkArray() { if (cap >= 0) fn_00c8f930(hkThreadMemory__s_threadMemory, d, (cap & 0x3fffffff) * sizeof(T), 24); } };
struct hkBaseObject { virtual ~hkBaseObject() {} };
struct hkpCollisionAgent { virtual ~hkpCollisionAgent(); virtual void w0(); virtual void w1(); virtual void w2(); virtual void w3(); virtual void w4(); virtual void w5(); virtual void w6(); virtual void w7(); virtual void f(void*); }; struct Kp { u32 k; hkpCollisionAgent* a; };
struct hkpShapeCollectionAgent { int z[3]; hkArray<Kp> c; };
extern "C" void fn_00db4940(hkpShapeCollectionAgent* t, void* x) { hkArray<Kp>& c = t->c; for (int i = 0; i < c.n; i++) c[i].a->f(x); }
