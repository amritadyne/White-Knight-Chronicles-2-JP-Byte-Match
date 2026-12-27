// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e67470 { char m_bool; hkBool_00e67470() {} hkBool_00e67470(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e67470 { int m_finishing; };
struct hkThreadMemory_00e67470 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e67470* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e67470 { hkBaseObject_00e67470() { }  hkBaseObject_00e67470(int) {} virtual ~hkBaseObject_00e67470() ; virtual void __first_virtual(); };
struct hkReferencedObject_00e67470 : hkBaseObject_00e67470 {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00e67470() : m_referenceCount(1) {} 
    hkReferencedObject_00e67470(hkFinishLoadedObjectFlag_00e67470) {}
    virtual ~hkReferencedObject_00e67470() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e67470* b = static_cast<hkReferencedObject_00e67470*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e67470* b = static_cast<hkReferencedObject_00e67470*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e67470> struct hkArray_00e67470 { T_00e67470* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e67470() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e67470(hkFinishLoadedObjectFlag_00e67470) {}
  ~hkArray_00e67470() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e67470), 24); }
  T_00e67470& operator[](int i) { return m_data[i]; } const T_00e67470& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e67470* begin() { return m_data; }
  void pushBack(const T_00e67470& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e67470)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Sz_00e67470 { u8 z[20]; u16 m_20, y, m_24; }; struct Bd_00e67470 { u8 z[28]; u8 m_28; u8 y[19]; const Sz_00e67470* m_48; int ty() const { return m_28; } }; struct Sb_00e67470 { u32 z[9]; u32 m_36, m_40; u32 y[2]; u32 m_52, m_56; u32 x[2]; u32 m_68, m_72; };
hkBool_00e67470 f_00e67470(const Sb_00e67470& s, u32 b_, int n) { const Bd_00e67470* const* b = (const Bd_00e67470* const*)b_; u32 q[2] = { s.m_40, s.m_56 }; u32 t = s.m_72; const Bd_00e67470* const* e = b + n; for (; b < e; b++) { const int k = (*b)->ty() > 4 ? 1 : 0; const Sz_00e67470* z = (*b)->m_48; t += z->m_24 * 4; q[k] += z->m_20; } if (s.m_68 < t || q[0] + 4 > s.m_36 || q[1] + 4 > s.m_52) return false; return true; }
// as ._Z10f_00e67470RK11Sb_00e67470ji 00e67470
