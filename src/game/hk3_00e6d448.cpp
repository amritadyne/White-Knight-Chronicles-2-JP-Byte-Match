// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e6d448 { char m_bool; hkBool_00e6d448() {} hkBool_00e6d448(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e6d448 { int m_finishing; };
struct hkThreadMemory_00e6d448 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e6d448* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e6d448 { hkBaseObject_00e6d448() {} virtual ~hkBaseObject_00e6d448() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e6d448 : hkBaseObject_00e6d448 {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00e6d448() { m_referenceCount = 1; } hkReferencedObject_00e6d448(const hkReferencedObject_00e6d448&) { m_referenceCount = 1; }
    hkReferencedObject_00e6d448(hkFinishLoadedObjectFlag_00e6d448) {}
    virtual ~hkReferencedObject_00e6d448() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e6d448* b = static_cast<hkReferencedObject_00e6d448*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e6d448* b = static_cast<hkReferencedObject_00e6d448*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e6d448> struct hkArray_00e6d448 { T_00e6d448* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e6d448() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e6d448(hkFinishLoadedObjectFlag_00e6d448) {}
  ~hkArray_00e6d448() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e6d448), 24); }
  T_00e6d448& operator[](int i) { return m_data[i]; } const T_00e6d448& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e6d448* begin() { return m_data; }
  void pushBack(const T_00e6d448& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e6d448)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct AA_00e6d448 { int x; }; struct AB_00e6d448 { int x; }; struct PS_00e6d448 : hkReferencedObject_00e6d448 { hkArray_00e6d448<void*> a8; hkArray_00e6d448<AB_00e6d448*> a20; hkArray_00e6d448<AA_00e6d448*> a32; hkArray_00e6d448<AA_00e6d448*> a44; void* m_56; u32 m_60; hkBool_00e6d448 m_64; PS_00e6d448(); virtual ~PS_00e6d448(); virtual void p0(); };
PS_00e6d448::PS_00e6d448() : m_56(0), m_60(0), m_64(true) {}
// as ._ZN11PS_00e6d448C1Ev 00e6d448
// as ._ZN11PS_00e6d448C2Ev 00e6da60
