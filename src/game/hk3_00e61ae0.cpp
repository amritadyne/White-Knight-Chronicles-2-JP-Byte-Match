// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e61ae0 { char m_bool; hkBool_00e61ae0() {} hkBool_00e61ae0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e61ae0 { int m_finishing; };
struct hkThreadMemory_00e61ae0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e61ae0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e61ae0 {  virtual ~hkBaseObject_00e61ae0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e61ae0 : hkBaseObject_00e61ae0 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e61ae0() { m_referenceCount = 1; } 
    hkReferencedObject_00e61ae0(hkFinishLoadedObjectFlag_00e61ae0) {}
    virtual ~hkReferencedObject_00e61ae0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e61ae0* b = static_cast<hkReferencedObject_00e61ae0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e61ae0* b = static_cast<hkReferencedObject_00e61ae0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e61ae0> struct hkArray_00e61ae0 { T_00e61ae0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e61ae0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e61ae0(hkFinishLoadedObjectFlag_00e61ae0) {}
  ~hkArray_00e61ae0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e61ae0), 24); }
  T_00e61ae0& operator[](int i) { return m_data[i]; } const T_00e61ae0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e61ae0* begin() { return m_data; }
  void pushBack(const T_00e61ae0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e61ae0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00e61ae0 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct In_00e61ae0 { hkV_00e61ae0 a, b; u32 z[38]; int m_184; }; struct Pr_00e61ae0 { hkV_00e61ae0 a, b, c; }; extern "C" void fn_01056ef4(Pr_00e61ae0& p, void* a, void* b);
void f_00e61ae0(void*, void*, void*, void*, In_00e61ae0& i, void* x, void* y) { Pr_00e61ae0 p; p.a = i.a; p.b = i.b; p.c.zero(); hkV_00e61ae0& c = p.c; c(0) = 1.0f; fn_01056ef4(p, x, y); c(0) = 0.0f; c(1) = 1.0f; fn_01056ef4(p, x, y); c(1) = 0.0f; c(2) = 1.0f; fn_01056ef4(p, x, y); i.m_184 += 3; }
// as ._Z10f_00e61ae0PvS_S_S_R11In_00e61ae0S_S_ 00e61ae0
