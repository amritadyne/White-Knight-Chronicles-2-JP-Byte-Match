// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f492e8 { char m_bool; hkBool_00f492e8() {} hkBool_00f492e8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f492e8 { int m_finishing; };
struct hkThreadMemory_00f492e8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f492e8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f492e8 {  virtual ~hkBaseObject_00f492e8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f492e8 : hkBaseObject_00f492e8 {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00f492e8() : m_referenceCount(1) {} 
    hkReferencedObject_00f492e8(hkFinishLoadedObjectFlag_00f492e8) {}
    virtual ~hkReferencedObject_00f492e8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f492e8* b = static_cast<hkReferencedObject_00f492e8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f492e8* b = static_cast<hkReferencedObject_00f492e8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f492e8> struct hkArray_00f492e8 { T_00f492e8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f492e8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f492e8(hkFinishLoadedObjectFlag_00f492e8) {}
  ~hkArray_00f492e8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f492e8), 24); }
  T_00f492e8& operator[](int i) { return m_data[i]; } const T_00f492e8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f492e8* begin() { return m_data; }
  void pushBack(const T_00f492e8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f492e8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct En_00f492e8; struct UA_00f492e8 : hkReferencedObject_00f492e8 { u32 z[5]; UA_00f492e8(En_00f492e8* e, u32 u) __asm__("._ZN14hkpUnaryActionC1EP9hkpEntityj"); virtual ~UA_00f492e8(); virtual void u0(); }; struct F9_00f492e8 { float a, b, c, d, e, f, g, h, i; F9_00f492e8() : a(0), b(0), c(0), d(0), e(0), f(0), g(0), h(0), i(0) {} }; struct VI_00f492e8 : UA_00f492e8 { u32 m_28, m_32, m_36, m_40, m_44, m_48, m_52, m_56, m_60, m_64, m_68; hkArray_00f492e8<u32> m_72; F9_00f492e8 m_84, m_120; u32 m_156; hkArray_00f492e8<u32> m_160; u32 y[5]; hkArray_00f492e8<u32> m_192; VI_00f492e8(En_00f492e8* e); virtual ~VI_00f492e8(); virtual void u0(); };
VI_00f492e8::VI_00f492e8(En_00f492e8* e) : UA_00f492e8(e, 0) { m_28 = 0; m_32 = 0; m_36 = 0; m_40 = 0; m_44 = 0; m_156 = 0; m_48 = 0; m_52 = 0; m_56 = 0; m_60 = 0; m_64 = 0; m_68 = 0; m_156 = 0; }
// as ._ZN11VI_00f492e8C2EP11En_00f492e8 00f492e8
