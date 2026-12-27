// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00ede9d8 { char m_bool; hkBool_00ede9d8() {} hkBool_00ede9d8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00ede9d8 { int m_finishing; };
struct hkThreadMemory_00ede9d8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00ede9d8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00ede9d8 { hkBaseObject_00ede9d8() { }  hkBaseObject_00ede9d8(int) {} virtual ~hkBaseObject_00ede9d8() ; virtual void __first_virtual(); };
struct hkReferencedObject_00ede9d8 : hkBaseObject_00ede9d8 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00ede9d8() : m_referenceCount(1) {} 
    hkReferencedObject_00ede9d8(hkFinishLoadedObjectFlag_00ede9d8) {}
    virtual ~hkReferencedObject_00ede9d8() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00ede9d8* b = static_cast<hkReferencedObject_00ede9d8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00ede9d8* b = static_cast<hkReferencedObject_00ede9d8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00ede9d8> struct hkArray_00ede9d8 { T_00ede9d8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00ede9d8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00ede9d8(hkFinishLoadedObjectFlag_00ede9d8) {}
  ~hkArray_00ede9d8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00ede9d8), 24); }
  T_00ede9d8& operator[](int i) { return m_data[i]; } const T_00ede9d8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00ede9d8* begin() { return m_data; }
  void pushBack(const T_00ede9d8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ede9d8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Bd_00ede9d8 { u8 z[164]; u16 m_164; u8 y[66]; u8 m_232; bool fx() const { if (m_232 == 5) return true; return m_232 == 4; } }; struct Pr_00ede9d8 { u32 z; Bd_00ede9d8* a; Bd_00ede9d8* b; }; struct Cn_00ede9d8 { u32 z[12]; Pr_00ede9d8* m_48; }; struct El_00ede9d8 { Cn_00ede9d8* m_0; u32 m_4; float m_8; }; struct Ls_00ede9d8 { El_00ede9d8* d; int n; int c; }; 
void f_00ede9d8(Ls_00ede9d8& l, int& k, const u8* const& q) { for (int i = k; i < l.n; i++) { Bd_00ede9d8* const* p = &l.d[i].m_0->m_48->a; if (q[p[0]->m_164] == 16 && q[p[1]->m_164] == 16) { const int& j = k++; El_00ede9d8& x = *(i + l.d); El_00ede9d8& y = l.d[j]; const El_00ede9d8 t = y; y = x; x = t; } } }
// as ._Z10f_00ede9d8R11Ls_00ede9d8RiRKPKh 00ede9d8
