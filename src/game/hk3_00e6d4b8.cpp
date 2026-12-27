// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e6d4b8 { char m_bool; hkBool_00e6d4b8() {} hkBool_00e6d4b8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e6d4b8 { int m_finishing; };
struct hkThreadMemory_00e6d4b8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e6d4b8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e6d4b8 {  virtual ~hkBaseObject_00e6d4b8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e6d4b8 : hkBaseObject_00e6d4b8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e6d4b8() { m_referenceCount = 1; } 
    hkReferencedObject_00e6d4b8(hkFinishLoadedObjectFlag_00e6d4b8) {}
    virtual ~hkReferencedObject_00e6d4b8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e6d4b8* b = static_cast<hkReferencedObject_00e6d4b8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e6d4b8* b = static_cast<hkReferencedObject_00e6d4b8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e6d4b8> struct hkArray_00e6d4b8 { T_00e6d4b8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e6d4b8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e6d4b8(hkFinishLoadedObjectFlag_00e6d4b8) {}
  ~hkArray_00e6d4b8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e6d4b8), 24); }
  T_00e6d4b8& operator[](int i) { return m_data[i]; } const T_00e6d4b8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e6d4b8* begin() { return m_data; }
  void pushBack(const T_00e6d4b8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e6d4b8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Rr_00e6d4b8 { void rr() const __asm__("fn_00c922e8"); }; static inline void ra(hkArray_00e6d4b8<Rr_00e6d4b8*>& a) { const int n = a.getSize(); for (int i = 0; i < n; i++) { if (a[i]) a[i]->rr(); } a.m_size = 0; } struct PS_00e6d4b8 { u32 z[2]; hkArray_00e6d4b8<Rr_00e6d4b8*> m_8, m_20, m_32, m_44; void rr(); };
void PS_00e6d4b8::rr() { ra(m_8); ra(m_44); ra(m_20); ra(m_32); }
// as ._ZN11PS_00e6d4b82rrEv 00e6d4b8
