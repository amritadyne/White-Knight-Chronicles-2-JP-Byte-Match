// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d869f8 { char m_bool; hkBool_00d869f8() {} hkBool_00d869f8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d869f8 { int m_finishing; };
struct hkThreadMemory_00d869f8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d869f8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d869f8 { virtual ~hkBaseObject_00d869f8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d869f8 : hkBaseObject_00d869f8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d869f8() { m_referenceCount = 1; }
    hkReferencedObject_00d869f8(hkFinishLoadedObjectFlag_00d869f8) {}
    virtual ~hkReferencedObject_00d869f8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d869f8* b = static_cast<hkReferencedObject_00d869f8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d869f8* b = static_cast<hkReferencedObject_00d869f8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d869f8> struct hkArray_00d869f8 { T_00d869f8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d869f8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d869f8(hkFinishLoadedObjectFlag_00d869f8) {}
  ~hkArray_00d869f8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d869f8), 24); }
  T_00d869f8& operator[](int i) { return m_data[i]; } const T_00d869f8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d869f8* begin() { return m_data; }
  void pushBack(const T_00d869f8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d869f8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Sh_00d869f8 : hkReferencedObject_00d869f8 { u32 m_8; int m_12; Sh_00d869f8(hkFinishLoadedObjectFlag_00d869f8 f) : hkReferencedObject_00d869f8(f) { if (f.m_finishing) m_12 = 0; } virtual void s0(); };
struct Ct_00d869f8 {  virtual void c0(); virtual ~Ct_00d869f8() {} }; struct SC_00d869f8 : Sh_00d869f8, Ct_00d869f8 { u8 m_20; u8 m_21; SC_00d869f8(hkFinishLoadedObjectFlag_00d869f8 f) : Sh_00d869f8(f) { if (f.m_finishing) { m_12 = 7; m_21 = 3; } } virtual void q0(); virtual void q1(); virtual void q2(); virtual void q3(); virtual void q4(); virtual void q5(); virtual void q6(); virtual void q7(); };
struct LS_00d869f8 : SC_00d869f8 { LS_00d869f8(hkFinishLoadedObjectFlag_00d869f8 f); virtual void l0(); virtual void l1(); virtual void l2(); virtual void l3(); virtual void l4(); };
LS_00d869f8::LS_00d869f8(hkFinishLoadedObjectFlag_00d869f8 f) : SC_00d869f8(f) { if (f.m_finishing) { m_12 = 9; m_21 = 0; } }
// as ._ZN11LS_00d869f8C1E33hkFinishLoadedObjectFlag_00d869f8 00d869f8
// as ._ZN11LS_00d869f8C2E33hkFinishLoadedObjectFlag_00d869f8 00d86a78
