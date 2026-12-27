// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d7dca0 { char m_bool; hkBool_00d7dca0() {} hkBool_00d7dca0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d7dca0 { int m_finishing; };
struct hkThreadMemory_00d7dca0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d7dca0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d7dca0 { hkBaseObject_00d7dca0() {} virtual ~hkBaseObject_00d7dca0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d7dca0 : hkBaseObject_00d7dca0 {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00d7dca0() { m_referenceCount = 1; } 
    hkReferencedObject_00d7dca0(hkFinishLoadedObjectFlag_00d7dca0) {}
    virtual ~hkReferencedObject_00d7dca0() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d7dca0* b = static_cast<hkReferencedObject_00d7dca0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d7dca0* b = static_cast<hkReferencedObject_00d7dca0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d7dca0> struct hkArray_00d7dca0 { T_00d7dca0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d7dca0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d7dca0(hkFinishLoadedObjectFlag_00d7dca0) {}
  ~hkArray_00d7dca0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d7dca0), 24); }
  T_00d7dca0& operator[](int i) { return m_data[i]; } const T_00d7dca0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d7dca0* begin() { return m_data; }
  void pushBack(const T_00d7dca0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d7dca0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Ct_00d7dca0 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual u32 fi(u32 k) const; }; struct Ca_00d7dca0 { u32 z[8]; u32 m_32; }; struct GF_00d7dca0 { u32 z[13]; u32 t[32]; bool l(u32 a, u32 b) const { return (t[a & 31] & (1 << (b & 31))) != 0; } bool i2(u32 a, u32 b) const { if (((a ^ b) & 0xffff0000) == 0 && (a & 0xffff0000) != 0) { if (((a >> 5) & 31) == ((b >> 10) & 31)) return false; if (((b >> 5) & 31) == ((a >> 10) & 31)) return false; return true; } return l(a, b); } hkBool_00d7dca0 i(const Ca_00d7dca0& a, const void* b, const Ct_00d7dca0& c, u32 k) const; }; hkBool_00d7dca0 GF_00d7dca0::i(const Ca_00d7dca0& a, const void* b, const Ct_00d7dca0& c, u32 k) const { const u32 n = c.fi(k); return i2(a.m_32, n); }
// as ._ZNK11GF_00d7dca01iERK11Ca_00d7dca0PKvRK11Ct_00d7dca0j 00d7dca0
