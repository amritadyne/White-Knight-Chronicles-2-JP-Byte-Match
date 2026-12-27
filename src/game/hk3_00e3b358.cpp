// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e3b358 { char m_bool; hkBool_00e3b358() {} hkBool_00e3b358(bool b) { m_bool = b; } operator bool() const { return 0 != m_bool; } };
struct hkFinishLoadedObjectFlag_00e3b358 { int m_finishing; };
struct hkThreadMemory_00e3b358 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e3b358* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e3b358 { hkBaseObject_00e3b358() {} virtual ~hkBaseObject_00e3b358() ; virtual void __first_virtual(); };
struct hkReferencedObject_00e3b358 : hkBaseObject_00e3b358 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00e3b358() : m_referenceCount(1) {} hkReferencedObject_00e3b358(const hkReferencedObject_00e3b358&) { m_referenceCount = 1; }
    hkReferencedObject_00e3b358(hkFinishLoadedObjectFlag_00e3b358) {}
    virtual ~hkReferencedObject_00e3b358() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e3b358* b = static_cast<hkReferencedObject_00e3b358*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e3b358* b = static_cast<hkReferencedObject_00e3b358*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e3b358> struct hkArray_00e3b358 { T_00e3b358* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e3b358() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e3b358(hkFinishLoadedObjectFlag_00e3b358) {}
  ~hkArray_00e3b358() { if ((0x80000000 & m_capacityAndFlags) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e3b358), 24); }
  T_00e3b358& operator[](int i) { return m_data[i]; } const T_00e3b358& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e3b358* begin() { return m_data; }
  void pushBack(const T_00e3b358& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e3b358)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Cn_00e3b358 { u32* m_0; u32 m_4, m_8; u32 y[9]; }; struct Ls_00e3b358 { Cn_00e3b358* d; u16 n; }; struct En_00e3b358 { u32 z[42]; Ls_00e3b358 m_168; };
u32* f_00e3b358(En_00e3b358* a, En_00e3b358* b) { En_00e3b358* e[2] = { a, b }; for (int i = 0; i < 2; i++) { En_00e3b358* p = e[i]; En_00e3b358* q = e[1 - i]; const Ls_00e3b358& s = p->m_168; for (int j = 0; j < s.n; j++) { const Cn_00e3b358& c = s.d[j]; if ((En_00e3b358*)(c.m_4 ^ c.m_8 ^ (u32)p) == q) return c.m_0; } } return 0; }
// as ._Z10f_00e3b358P11En_00e3b358S0_ 00e3b358
