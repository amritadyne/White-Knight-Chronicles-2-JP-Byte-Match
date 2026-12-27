// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f5dee0 { char m_bool; hkBool_00f5dee0() {} hkBool_00f5dee0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f5dee0 { int m_finishing; };
struct hkThreadMemory_00f5dee0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f5dee0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f5dee0 {  virtual ~hkBaseObject_00f5dee0() ; virtual void __first_virtual(); };
struct hkReferencedObject_00f5dee0 : hkBaseObject_00f5dee0 {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f5dee0() : m_referenceCount(1) {} 
    hkReferencedObject_00f5dee0(hkFinishLoadedObjectFlag_00f5dee0) {}
    virtual ~hkReferencedObject_00f5dee0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f5dee0* b = static_cast<hkReferencedObject_00f5dee0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f5dee0* b = static_cast<hkReferencedObject_00f5dee0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f5dee0> struct hkArray_00f5dee0 { T_00f5dee0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f5dee0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f5dee0(hkFinishLoadedObjectFlag_00f5dee0) {}
  ~hkArray_00f5dee0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f5dee0), 24); }
  T_00f5dee0& operator[](int i) { return m_data[i]; } const T_00f5dee0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f5dee0* begin() { return m_data; }
  void pushBack(const T_00f5dee0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f5dee0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Au_00f5dee0 { u8* d; int n; int c; void gr(int k) __asm__("fn_010572f4"); void pb(int v) { if (n == (c & 0x3fffffff)) gr(1); d[n++] = v; } }; struct Af_00f5dee0 { float* d; int n; int c; const float& operator[](int i) const { return d[i]; } }; struct Qw_00f5dee0 { u32 z[3]; float m_12; u32 y[5]; int m_36; u32 x[18]; Au_00f5dee0 m_112; static inline int qq(float v, float m, int k) { return (int)(v / m * (k - 1) + 0.5); } void wr(int a, u8 b, const Af_00f5dee0& f); };
void Qw_00f5dee0::wr(int a, u8 b, const Af_00f5dee0& f) { Au_00f5dee0& A = m_112; const int k = (a + 1) + b; A.pb(0); A.pb(0); *(u16*)&A.d[A.n - 2] = a; A.pb(b); for (int i = 0; i <= k; i++) { A.pb(qq(f[i], m_12, m_36)); } }
// as ._ZN11Qw_00f5dee02wrEihRK11Af_00f5dee0 00f5dee0
