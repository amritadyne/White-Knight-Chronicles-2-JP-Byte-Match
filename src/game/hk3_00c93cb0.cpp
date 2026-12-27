// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00c93cb0 { char m_bool; hkBool_00c93cb0() {} hkBool_00c93cb0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00c93cb0 { int m_finishing; };
struct hkThreadMemory_00c93cb0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00c93cb0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00c93cb0 { hkBaseObject_00c93cb0() { }  hkBaseObject_00c93cb0(int) {} virtual ~hkBaseObject_00c93cb0() ; virtual void __first_virtual(); };
struct hkReferencedObject_00c93cb0 : hkBaseObject_00c93cb0 {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00c93cb0() { m_referenceCount = 1; } 
    hkReferencedObject_00c93cb0(hkFinishLoadedObjectFlag_00c93cb0) {}
    virtual ~hkReferencedObject_00c93cb0() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00c93cb0* b = static_cast<hkReferencedObject_00c93cb0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00c93cb0* b = static_cast<hkReferencedObject_00c93cb0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00c93cb0> struct hkArray_00c93cb0 { T_00c93cb0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00c93cb0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00c93cb0(hkFinishLoadedObjectFlag_00c93cb0) {}
  ~hkArray_00c93cb0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00c93cb0), 24); }
  T_00c93cb0& operator[](int i) { return m_data[i]; } const T_00c93cb0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00c93cb0* begin() { return m_data; }
  void pushBack(const T_00c93cb0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00c93cb0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
enum En1 { E10, E11 }; struct St_00c93cb0 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void sb(const void* p, int n); }; struct Mb_00c93cb0 { u32 z[6]; int sz() const __asm__("fn_00c94bcc"); }; struct CL_00c93cb0 { u32 a; const CL_00c93cb0* m_4; u32 y[4]; const Mb_00c93cb0* m_24; int m_28; const int* m_32; int no() const { int n = m_28; const CL_00c93cb0* p = this; while (p->m_4) { p = p->m_4; n += p->m_28; } return n; } __attribute__((always_inline)) En1 fw_gd(int i, St_00c93cb0& o) const; };
inline En1 CL_00c93cb0::fw_gd(int i, St_00c93cb0& o)  const { const CL_00c93cb0* c = this; int k = i - no(); while (c) { k += c->m_28; if (k >= 0) break; c = c->m_4; } if (c == 0) return E11; if (c->m_32 != 0 && c->m_32[k] >= 0) { o.sb((const char*)c->m_32 + c->m_32[k], c->m_24[k].sz()); return E10; } return E11; }
En1 f_00c93cb0(const CL_00c93cb0* self, int i, St_00c93cb0& o) { return (self)->fw_gd(i, o); }
// as ._Z10f_00c93cb0PK11CL_00c93cb0iR11St_00c93cb0 00c93cb0
