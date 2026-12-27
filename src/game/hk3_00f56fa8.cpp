// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f56fa8 { char m_bool; hkBool_00f56fa8() {} hkBool_00f56fa8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f56fa8 { int m_finishing; };
struct hkThreadMemory_00f56fa8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f56fa8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f56fa8 {  virtual ~hkBaseObject_00f56fa8() ; virtual void __first_virtual(); };
struct hkReferencedObject_00f56fa8 : hkBaseObject_00f56fa8 {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00f56fa8() : m_referenceCount(1) {} 
    hkReferencedObject_00f56fa8(hkFinishLoadedObjectFlag_00f56fa8) {}
    virtual ~hkReferencedObject_00f56fa8() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f56fa8* b = static_cast<hkReferencedObject_00f56fa8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f56fa8* b = static_cast<hkReferencedObject_00f56fa8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f56fa8> struct hkArray_00f56fa8 { T_00f56fa8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f56fa8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f56fa8(hkFinishLoadedObjectFlag_00f56fa8) {}
  ~hkArray_00f56fa8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f56fa8), 24); }
  T_00f56fa8& operator[](int i) { return m_data[i]; } const T_00f56fa8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f56fa8* begin() { return m_data; }
  void pushBack(const T_00f56fa8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f56fa8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct To_00f56fa8 { float m_0, m_4; float* m_8; u8 m_12; hkBool_00f56fa8 m_13; }; struct Tr_00f56fa8 : hkReferencedObject_00f56fa8 { virtual void t2(); virtual float s5(const void* w, To_00f56fa8& o); virtual float s6(const void* w, To_00f56fa8& o); virtual hkBool_00f56fa8 s7(const void* w, To_00f56fa8& o); virtual void s8(float t, const void* w, To_00f56fa8& o); u32 z[8]; hkArray_00f56fa8<float> m_40; void up(float t, const void* w, To_00f56fa8& o); }; void Tr_00f56fa8::up(float t, const void* w, To_00f56fa8& o) { o.m_13 = s7(w, o); o.m_4 = s5(w, o); o.m_0 = s6(w, o); hkArray_00f56fa8<float>& a = m_40; for (int i = 0; i < a.m_size; i++) o.m_8[i] = o.m_4 * a[i]; s8(t, w, o); }
// as ._ZN11Tr_00f56fa82upEfPKvR11To_00f56fa8 00f56fa8
