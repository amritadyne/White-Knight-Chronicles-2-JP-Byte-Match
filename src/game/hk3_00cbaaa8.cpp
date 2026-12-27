// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cbaaa8 { char m_bool; hkBool_00cbaaa8() {} hkBool_00cbaaa8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cbaaa8 { int m_finishing; };
struct hkThreadMemory_00cbaaa8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cbaaa8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cbaaa8 {  virtual ~hkBaseObject_00cbaaa8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cbaaa8 : hkBaseObject_00cbaaa8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cbaaa8() { m_referenceCount = 1; } 
    hkReferencedObject_00cbaaa8(hkFinishLoadedObjectFlag_00cbaaa8) {}
    virtual ~hkReferencedObject_00cbaaa8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cbaaa8* b = static_cast<hkReferencedObject_00cbaaa8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cbaaa8* b = static_cast<hkReferencedObject_00cbaaa8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cbaaa8> struct hkArray_00cbaaa8 { T_00cbaaa8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cbaaa8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cbaaa8(hkFinishLoadedObjectFlag_00cbaaa8) {}
  ~hkArray_00cbaaa8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cbaaa8), 24); }
  T_00cbaaa8& operator[](int i) { return m_data[i]; } const T_00cbaaa8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cbaaa8* begin() { return m_data; }
  void pushBack(const T_00cbaaa8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cbaaa8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Mm_00cbaaa8 { virtual void m0(); virtual void m1(); virtual void m2(); virtual void m3(); virtual void m4(); virtual void m5(); virtual void m6(); virtual void m7(); virtual void m8(); virtual void m9(); virtual void m10(); virtual void m11(); virtual void m12(); virtual void m13(); virtual void m14(); virtual void m15(); virtual void m16(); virtual int al(int n); }; extern Mm_00cbaaa8* g_01557290; struct Ls_00cbaaa8 { virtual void l0(); virtual void l1(); virtual void l2(); virtual void l3(); virtual void l4(); virtual void l5(); virtual void ad(int k, const void* o, const char* s, int n, int r); }; extern "C" int fn_00c86adc(const char*); struct TC_00cbaaa8 { const void* m_0; void f(const char* s, Ls_00cbaaa8* l); }; void TC_00cbaaa8::f(const char* s, Ls_00cbaaa8* l) { if (s) { const int n = fn_00c86adc(s) + 1; const int r = g_01557290->al(n); l->ad(1, m_0, s, n, r); } }
// as ._ZN11TC_00cbaaa81fEPKcP11Ls_00cbaaa8 00cbaaa8
