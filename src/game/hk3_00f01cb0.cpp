// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f01cb0 { char m_bool; hkBool_00f01cb0() {} hkBool_00f01cb0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f01cb0 { int m_finishing; };
struct hkThreadMemory_00f01cb0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f01cb0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f01cb0 { hkBaseObject_00f01cb0() { }  hkBaseObject_00f01cb0(int) {} virtual ~hkBaseObject_00f01cb0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f01cb0 : hkBaseObject_00f01cb0 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00f01cb0() { m_referenceCount = 1; } 
    hkReferencedObject_00f01cb0(hkFinishLoadedObjectFlag_00f01cb0) {}
    virtual ~hkReferencedObject_00f01cb0() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f01cb0* b = static_cast<hkReferencedObject_00f01cb0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f01cb0* b = static_cast<hkReferencedObject_00f01cb0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f01cb0> struct hkArray_00f01cb0 { T_00f01cb0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f01cb0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f01cb0(hkFinishLoadedObjectFlag_00f01cb0) {}
  ~hkArray_00f01cb0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f01cb0), 24); }
  T_00f01cb0& operator[](int i) { return m_data[i]; } const T_00f01cb0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f01cb0* begin() { return m_data; }
  void pushBack(const T_00f01cb0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f01cb0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Mp_00f01cb0 { u32 d; int n; int m_8; u32 y; u64 g(u64 k, u64 d) const __asm__("fn_00cb89d4"); void rm(u64 k) __asm__("fn_00cb8c50"); void in(u64 k, u64 v) __asm__("fn_00cb97f4"); int fk(u64 k) const __asm__("fn_00cb8a50"); }; static inline u64 ky(u64 a, u64 b) { if (a < b) return (a << 32) + b; return (b << 32) + a; } struct CF_00f01cb0 { u32 z[12]; Mp_00f01cb0 m_48; int r(u64 a, u64 b); };
int CF_00f01cb0::r(u64 a, u64 b) { const u64 k = ky(a, b); Mp_00f01cb0& m = m_48; const u64 v = m.g(k, 0); if (!v) return 0; const u64 n = v - 1; if (n) m.in(k, n); else m.rm(k); return (int)n; }
// as ._ZN11CF_00f01cb01rEyy 00f01cb0
