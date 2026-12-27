// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e65eac { char m_bool; hkBool_00e65eac() {} hkBool_00e65eac(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e65eac { int m_finishing; };
struct hkThreadMemory_00e65eac { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e65eac* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e65eac { virtual ~hkBaseObject_00e65eac() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e65eac : hkBaseObject_00e65eac {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e65eac() { m_referenceCount = 1; }
    hkReferencedObject_00e65eac(hkFinishLoadedObjectFlag_00e65eac) {}
    virtual ~hkReferencedObject_00e65eac() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e65eac* b = static_cast<hkReferencedObject_00e65eac*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e65eac* b = static_cast<hkReferencedObject_00e65eac*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e65eac> struct hkArray_00e65eac { T_00e65eac* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e65eac() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e65eac(hkFinishLoadedObjectFlag_00e65eac) {}
  ~hkArray_00e65eac() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e65eac), 24); }
  T_00e65eac& operator[](int i) { return m_data[i]; } const T_00e65eac& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e65eac* begin() { return m_data; }
  void pushBack(const T_00e65eac& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e65eac)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkpConstraintMotor_00e65eac : hkReferencedObject_00e65eac { s8 m_type; enum T_00e65eac { T0 }; hkpConstraintMotor_00e65eac(T_00e65eac t = T0) : m_type(t) {} virtual ~hkpConstraintMotor_00e65eac() {} virtual void motor() const; };
struct hkpLimitedForceConstraintMotor_00e65eac : hkpConstraintMotor_00e65eac { float m_minForce, m_maxForce; hkpLimitedForceConstraintMotor_00e65eac() : m_minForce(-1e6f), m_maxForce(1e6f) {} virtual ~hkpLimitedForceConstraintMotor_00e65eac() {} void setMaxForce(float f) { set(-f, f); } void set(float a, float b) { m_minForce = a; m_maxForce = b; } virtual void lf(); };
static inline void sm(hkpLimitedForceConstraintMotor_00e65eac* m, float f) { m->m_minForce = -f; m->m_maxForce = f; }
struct SM_00e65eac : hkpLimitedForceConstraintMotor_00e65eac { float m_springConstant, m_springDamping; SM_00e65eac(float a, float b, float c); virtual void step(); virtual ~SM_00e65eac() {} };
SM_00e65eac::SM_00e65eac(float a, float b, float c) : m_springConstant(a), m_springDamping(b) { setMaxForce(c); m_type = 3; m_springConstant = a; m_springDamping = b; }
// as ._ZN11SM_00e65eacC1Efff 00e65eac
// as ._ZN11SM_00e65eacC2Efff 00e65fa0
