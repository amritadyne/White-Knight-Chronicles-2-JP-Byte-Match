// hkpSpringDamperConstraintMotor::clone. Its logic and class layout were read with the help of the public
// Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
#include "wkc2.h"
struct hkThreadMemory; extern __thread hkThreadMemory* hkThreadMemory__s_threadMemory;
extern "C" void* fn_00c8f588(hkThreadMemory*, int, int); extern "C" void fn_00c8f930(hkThreadMemory*, void*, int, int);
extern "C" void fn_00c90708(hkThreadMemory*, void*); extern "C" void fn_00c922e8(const void*);
template <class T> struct hkArray { T* d; int n; int cap; T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; }
  ~hkArray() { if (cap >= 0) fn_00c8f930(hkThreadMemory__s_threadMemory, d, (cap & 0x3fffffff) * sizeof(T), 24); } };
struct hkBaseObject { virtual ~hkBaseObject() {} };
struct hkReferencedObject : hkBaseObject { u16 size, count; hkReferencedObject() { count = 1; } hkReferencedObject(const hkReferencedObject&) { count = 1; } virtual ~hkReferencedObject() {}
  void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* p = (hkReferencedObject*)fn_00c8f588(hkThreadMemory__s_threadMemory, n, 44); p->size = n; return p; }
  void operator delete(void* p) { fn_00c8f930(hkThreadMemory__s_threadMemory, p, ((hkReferencedObject*)p)->size, 44); } void removeReference() const { fn_00c922e8(this); } };
struct hkpConstraintMotor : hkReferencedObject { u8 type; virtual ~hkpConstraintMotor() {} };
struct hkpLimitedForceConstraintMotor : hkpConstraintMotor { float minForce, maxForce; virtual ~hkpLimitedForceConstraintMotor() {} };
struct hkpSpringDamperConstraintMotor : hkpLimitedForceConstraintMotor { float a, b;  virtual ~hkpSpringDamperConstraintMotor() {} virtual hkpConstraintMotor* clone() const; };
extern "C" hkpConstraintMotor* fn_00e65e08(const hkpSpringDamperConstraintMotor* t) { return new hkpSpringDamperConstraintMotor(*t); }
