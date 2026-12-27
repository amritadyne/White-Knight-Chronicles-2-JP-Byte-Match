// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e65b04 { char m_bool; hkBool_00e65b04() {} hkBool_00e65b04(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e65b04 { int m_finishing; };
struct hkThreadMemory_00e65b04 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e65b04* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e65b04 { virtual ~hkBaseObject_00e65b04() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e65b04 : hkBaseObject_00e65b04 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e65b04() { m_referenceCount = 1; }
    hkReferencedObject_00e65b04(hkFinishLoadedObjectFlag_00e65b04) {}
    virtual ~hkReferencedObject_00e65b04() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e65b04* b = static_cast<hkReferencedObject_00e65b04*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e65b04* b = static_cast<hkReferencedObject_00e65b04*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e65b04> struct hkArray_00e65b04 { T_00e65b04* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e65b04() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e65b04(hkFinishLoadedObjectFlag_00e65b04) {}
  ~hkArray_00e65b04() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e65b04), 24); }
  T_00e65b04& operator[](int i) { return m_data[i]; } const T_00e65b04& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e65b04* begin() { return m_data; }
  void pushBack(const T_00e65b04& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e65b04)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkpConstraintMotor_00e65b04 : hkReferencedObject_00e65b04 { u8 m_type; enum T_00e65b04 { T0 }; hkpConstraintMotor_00e65b04(T_00e65b04 t = T0) : m_type(t) {} virtual ~hkpConstraintMotor_00e65b04() {} virtual void motor() const; };
struct hkpLimitedForceConstraintMotor_00e65b04 : hkpConstraintMotor_00e65b04 { float m_minForce, m_maxForce; hkpLimitedForceConstraintMotor_00e65b04() { setMaxForce(1e6f); } virtual ~hkpLimitedForceConstraintMotor_00e65b04() {} void setMaxForce(float f) { b(-f); a(f); } void a(float f) { m_maxForce = f; } void b(float f) { m_minForce = f; } virtual void lf(); };
static inline void sm(hkpLimitedForceConstraintMotor_00e65b04* m, float f) { m->m_maxForce = f; m->m_minForce = -f; }
struct CM_00e65b04 : hkpLimitedForceConstraintMotor_00e65b04 { u32 m_20; u32 m_24; CM_00e65b04(u32 a, u32 b); virtual void step(); virtual ~CM_00e65b04() {} };
CM_00e65b04::CM_00e65b04(u32 a, u32 b) : m_24(a) { m_type = 4; m_24 = a; setMaxForce(1e6f); m_20 = b; }
// as ._ZN11CM_00e65b04C1Ejj 00e65b04
// as ._ZN11CM_00e65b04C2Ejj 00e65b54
