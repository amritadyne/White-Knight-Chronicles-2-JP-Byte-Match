// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cf40f0 { char m_bool; hkBool_00cf40f0() {} hkBool_00cf40f0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cf40f0 { int m_finishing; };
struct hkThreadMemory_00cf40f0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cf40f0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cf40f0 {  virtual ~hkBaseObject_00cf40f0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cf40f0 : hkBaseObject_00cf40f0 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cf40f0() { m_referenceCount = 1; } 
    hkReferencedObject_00cf40f0(hkFinishLoadedObjectFlag_00cf40f0) {}
    virtual ~hkReferencedObject_00cf40f0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cf40f0* b = static_cast<hkReferencedObject_00cf40f0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cf40f0* b = static_cast<hkReferencedObject_00cf40f0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cf40f0> struct hkArray_00cf40f0 { T_00cf40f0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cf40f0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cf40f0(hkFinishLoadedObjectFlag_00cf40f0) {}
  ~hkArray_00cf40f0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cf40f0), 24); }
  T_00cf40f0& operator[](int i) { return m_data[i]; } const T_00cf40f0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cf40f0* begin() { return m_data; }
  void pushBack(const T_00cf40f0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cf40f0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct SM_00cf40f0 { int m[3]; SM_00cf40f0() __asm__("fn_01056a94"); };
struct Cs_00cf40f0 { const void* p; };
struct NR_00cf40f0 : hkReferencedObject_00cf40f0 { virtual const void* n1(const char*); virtual const void* n2(const char*); virtual void getClasses(hkArray_00cf40f0<const void*>& a) const; };
struct DR_00cf40f0 : NR_00cf40f0 { const char* m_8; SM_00cf40f0 m_12; DR_00cf40f0() : m_8(0) {} virtual void d0(); virtual void reg(const void* c, const char* n); void merge(const NR_00cf40f0& r) { hkArray_00cf40f0<const void*> cs; r.getClasses(cs); for (int i = 0; i < cs.getSize(); ++i) reg(cs[i], 0); } };
struct VR_00cf40f0 : DR_00cf40f0 { VR_00cf40f0(const NR_00cf40f0* r); virtual void v0(); };
VR_00cf40f0::VR_00cf40f0(const NR_00cf40f0* r) { if (r) merge(*r); }
// as ._ZN11VR_00cf40f0C1EPK11NR_00cf40f0 00cf40f0
// as ._ZN11VR_00cf40f0C2EPK11NR_00cf40f0 00cf4258
