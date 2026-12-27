// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e65ef8 { char m_bool; hkBool_00e65ef8() {} hkBool_00e65ef8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e65ef8 { int m_finishing; };
struct hkThreadMemory_00e65ef8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e65ef8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e65ef8 { virtual ~hkBaseObject_00e65ef8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e65ef8 : hkBaseObject_00e65ef8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e65ef8() { m_referenceCount = 1; }
    hkReferencedObject_00e65ef8(hkFinishLoadedObjectFlag_00e65ef8) {}
    virtual ~hkReferencedObject_00e65ef8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e65ef8* b = static_cast<hkReferencedObject_00e65ef8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e65ef8* b = static_cast<hkReferencedObject_00e65ef8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e65ef8> struct hkArray_00e65ef8 { T_00e65ef8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e65ef8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e65ef8(hkFinishLoadedObjectFlag_00e65ef8) {}
  ~hkArray_00e65ef8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e65ef8), 24); }
  T_00e65ef8& operator[](int i) { return m_data[i]; } const T_00e65ef8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e65ef8* begin() { return m_data; }
  void pushBack(const T_00e65ef8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e65ef8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkpConstraintMotor_00e65ef8 : hkReferencedObject_00e65ef8 { s8 m_type; enum T_00e65ef8 { T0 }; hkpConstraintMotor_00e65ef8(T_00e65ef8 t = T0) : m_type(t) {} virtual ~hkpConstraintMotor_00e65ef8() {} virtual void motor() const; };
struct hkpLimitedForceConstraintMotor_00e65ef8 : hkpConstraintMotor_00e65ef8 { float m_minForce, m_maxForce; hkpLimitedForceConstraintMotor_00e65ef8() : m_minForce(-1e6f), m_maxForce(1e6f) {} virtual ~hkpLimitedForceConstraintMotor_00e65ef8() {} void setMaxForce(float f) { set(-f, f); } void set(float a, float b) { m_maxForce = b; m_minForce = a; } virtual void lf(); };
static inline void sm(hkpLimitedForceConstraintMotor_00e65ef8* m, float f) { m->m_maxForce = f; m->m_minForce = -f; }
struct SM_00e65ef8 : hkpLimitedForceConstraintMotor_00e65ef8 { float m_springConstant, m_springDamping; SM_00e65ef8(); virtual void step();  };
SM_00e65ef8::SM_00e65ef8() : m_springConstant(0), m_springDamping(0) { setMaxForce(1e6f); m_springConstant = 0; m_type = 3; m_springDamping = 0; }
// as ._ZN11SM_00e65ef8C1Ev 00e65ef8
// as ._ZN11SM_00e65ef8C2Ev 00e65f4c
