// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dd3be8 { char m_bool; hkBool_00dd3be8() {} hkBool_00dd3be8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dd3be8 { int m_finishing; };
struct hkThreadMemory_00dd3be8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dd3be8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dd3be8 {  virtual ~hkBaseObject_00dd3be8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dd3be8 : hkBaseObject_00dd3be8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00dd3be8() { m_referenceCount = 1; } 
    hkReferencedObject_00dd3be8(hkFinishLoadedObjectFlag_00dd3be8) {}
    virtual ~hkReferencedObject_00dd3be8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dd3be8* b = static_cast<hkReferencedObject_00dd3be8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dd3be8* b = static_cast<hkReferencedObject_00dd3be8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dd3be8> struct hkArray_00dd3be8 { T_00dd3be8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dd3be8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dd3be8(hkFinishLoadedObjectFlag_00dd3be8) {}
  ~hkArray_00dd3be8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dd3be8), 24); }
  T_00dd3be8& operator[](int i) { return m_data[i]; } const T_00dd3be8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dd3be8* begin() { return m_data; }
  void pushBack(const T_00dd3be8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dd3be8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Ft_00dd3be8 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual hkBool_00dd3be8 ck(const void* p0, const void* p1, const void* p2, const void* p3, const void* p4, const void* p5, const void* p6) const; }; struct FL_00dd3be8 { u32 z[12]; hkArray_00dd3be8<Ft_00dd3be8*> m_48; hkBool_00dd3be8 f(const void* p0, const void* p1, const void* p2, const void* p3, const void* p4, const void* p5, const void* p6) const; };
hkBool_00dd3be8 FL_00dd3be8::f(const void* p0, const void* p1, const void* p2, const void* p3, const void* p4, const void* p5, const void* p6) const { const int n = m_48.getSize(); for (int i = 0; i < n; i++) { if (!m_48[n - 1 - i]->ck(p0, p1, p2, p3, p4, p5, p6)) return false; } return true; }
// as ._ZNK11FL_00dd3be81fEPKvS1_S1_S1_S1_S1_S1_ 00dd3be8
