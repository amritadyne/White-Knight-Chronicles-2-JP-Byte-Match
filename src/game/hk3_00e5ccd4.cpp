// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e5ccd4 { char m_bool; hkBool_00e5ccd4() {} hkBool_00e5ccd4(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e5ccd4 { int m_finishing; };
struct hkThreadMemory_00e5ccd4 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e5ccd4* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e5ccd4 {  virtual ~hkBaseObject_00e5ccd4() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e5ccd4 : hkBaseObject_00e5ccd4 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e5ccd4() { m_referenceCount = 1; } 
    hkReferencedObject_00e5ccd4(hkFinishLoadedObjectFlag_00e5ccd4) {}
    virtual ~hkReferencedObject_00e5ccd4() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e5ccd4* b = static_cast<hkReferencedObject_00e5ccd4*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e5ccd4* b = static_cast<hkReferencedObject_00e5ccd4*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e5ccd4> struct hkArray_00e5ccd4 { T_00e5ccd4* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e5ccd4() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e5ccd4(hkFinishLoadedObjectFlag_00e5ccd4) {}
  ~hkArray_00e5ccd4() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e5ccd4), 24); }
  T_00e5ccd4& operator[](int i) { return m_data[i]; } const T_00e5ccd4& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e5ccd4* begin() { return m_data; }
  void pushBack(const T_00e5ccd4& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e5ccd4)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct O_00e5ccd4 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual hkBool_00e5ccd4 x(); }; struct Ct_00e5ccd4 { u32 z[6]; O_00e5ccd4* m_24; };
hkBool_00e5ccd4 f_00e5ccd4(Ct_00e5ccd4* c) { return c->m_24->x(); }
// as ._Z10f_00e5ccd4P11Ct_00e5ccd4 00e5ccd4
