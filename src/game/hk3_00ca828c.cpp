// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00ca828c { char m_bool; hkBool_00ca828c() {} hkBool_00ca828c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00ca828c { int m_finishing; };
struct hkThreadMemory_00ca828c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00ca828c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00ca828c {  virtual ~hkBaseObject_00ca828c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00ca828c : hkBaseObject_00ca828c {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00ca828c() { m_referenceCount = 1; } 
    hkReferencedObject_00ca828c(hkFinishLoadedObjectFlag_00ca828c) {}
    virtual ~hkReferencedObject_00ca828c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00ca828c* b = static_cast<hkReferencedObject_00ca828c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00ca828c* b = static_cast<hkReferencedObject_00ca828c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00ca828c> struct hkArray_00ca828c { T_00ca828c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00ca828c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00ca828c(hkFinishLoadedObjectFlag_00ca828c) {}
  ~hkArray_00ca828c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00ca828c), 24); }
  T_00ca828c& operator[](int i) { return m_data[i]; } const T_00ca828c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00ca828c* begin() { return m_data; }
  void pushBack(const T_00ca828c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ca828c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct O_00ca828c { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual hkBool_00ca828c x() const; }; struct IA_00ca828c { u32 z[2]; const O_00ca828c* m_8; u32 y; int m_16, m_20; hkBool_00ca828c o() const; };
hkBool_00ca828c IA_00ca828c::o() const { if (m_8) return m_8->x(); return m_16 != m_20; }
// as ._ZNK11IA_00ca828c1oEv 00ca828c
