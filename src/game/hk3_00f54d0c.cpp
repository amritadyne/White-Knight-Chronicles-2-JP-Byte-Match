// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f54d0c { char m_bool; hkBool_00f54d0c() {} hkBool_00f54d0c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f54d0c { int m_finishing; };
struct hkThreadMemory_00f54d0c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f54d0c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f54d0c { hkBaseObject_00f54d0c() { }  hkBaseObject_00f54d0c(int) {} virtual ~hkBaseObject_00f54d0c() ; virtual void __first_virtual(); };
struct hkReferencedObject_00f54d0c : hkBaseObject_00f54d0c {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00f54d0c() : m_referenceCount(1) {} hkReferencedObject_00f54d0c(const hkReferencedObject_00f54d0c&) { m_referenceCount = 1; }
    hkReferencedObject_00f54d0c(hkFinishLoadedObjectFlag_00f54d0c) {}
    virtual ~hkReferencedObject_00f54d0c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f54d0c* b = static_cast<hkReferencedObject_00f54d0c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f54d0c* b = static_cast<hkReferencedObject_00f54d0c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f54d0c> struct hkArray_00f54d0c { T_00f54d0c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f54d0c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f54d0c(hkFinishLoadedObjectFlag_00f54d0c) {}
  ~hkArray_00f54d0c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f54d0c), 24); }
  T_00f54d0c& operator[](int i) { return m_data[i]; } const T_00f54d0c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f54d0c* begin() { return m_data; }
  void pushBack(const T_00f54d0c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f54d0c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Tm_00f54d0c { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void* al(int n); virtual void fr(void* p); int z[3]; char* m_16; int y; char* m_24; char* m_28; void dc(void* p, int n, int k) __asm__("fn_01057194"); char* gt(int n) { char* r = m_16; char* e = r + n; if ((u32)m_28 < (u32)e) return (char*)al(n); m_16 = e; return r; } void rl(void* p) { m_16 = (char*)p; if ((int)m_24 == (int)p) fr(m_24); } }; extern __thread Tm_00f54d0c* tls_m __asm__("hkThreadMemory__s_threadMemoryInstance"); extern "C" { void fn_010571c4(void* a, int n, int s); void fn_010572f4(void* a, int s); } template <class T_00f54d0c> struct Ar_00f54d0c { T_00f54d0c* d; int n; int c; Ar_00f54d0c() { d = 0; n = 0; c = 0x80000000; } ~Ar_00f54d0c() { if (c >= 0) tls_m->dc(d, (c & 0x3fffffff) * sizeof(T_00f54d0c), 24); } void rv(int k) { const int q = c & 0x3fffffff; if (q < k) { const int m = q * 2; fn_010571c4(this, k < m ? m : k, sizeof(T_00f54d0c)); } } void ss(int k) { rv(k); n = k; } void sf(int k, T_00f54d0c f) { rv(k); for (int i = n; i < k; i++) d[i] = f; n = k; } void pb(const T_00f54d0c& t) { if (n == (c & 0x3fffffff)) fn_010572f4(this, sizeof(T_00f54d0c)); d[n++] = t; } }; template <class T_00f54d0c> struct La_00f54d0c : Ar_00f54d0c<T_00f54d0c> { T_00f54d0c* s; La_00f54d0c(int k) { T_00f54d0c* q = (T_00f54d0c*)tls_m->gt((k * sizeof(T_00f54d0c) + 16) & ~15); this->d = q; s = q; this->c = k | 0x80000000; } ~La_00f54d0c() { tls_m->rl(s); } }; struct Wo_00f54d0c { V4 z[6]; }; struct Vi_00f54d0c; struct Wc_00f54d0c { virtual void s0(); virtual void s1(); virtual void s2(); virtual void s3(); virtual void s4(); virtual void go(float f, Vi_00f54d0c* v, Wo_00f54d0c* o); }; struct Vd_00f54d0c { u32 z[8]; u8 m_32; }; struct Vi_00f54d0c { u32 z[7]; Vd_00f54d0c* m_28; u32 y[7]; Wc_00f54d0c* m_60; }; struct Si_00f54d0c { u32 z[8]; float m_32; }; extern "C" { void fn_00f48a78(Vi_00f54d0c* v); void fn_00f4d698(Vi_00f54d0c* v, const Si_00f54d0c& s, Wo_00f54d0c* o); } struct Vm_00f54d0c : hkReferencedObject_00f54d0c { hkArray_00f54d0c<Vi_00f54d0c*> m_8; void st(const Si_00f54d0c& s); }; void Vm_00f54d0c::st(const Si_00f54d0c& s) { La_00f54d0c<Wo_00f54d0c> o(16); hkArray_00f54d0c<Vi_00f54d0c*>& ar = m_8; const int n = ar.m_size; for (int i = 0; i < n; i++) { Vi_00f54d0c* v = m_8[i]; const u8 k = v->m_28->m_32; o.ss(k); fn_00f48a78(v); v->m_60->go(s.m_32, v, o.d); fn_00f4d698(v, s, o.d); } }
// as ._ZN11Vm_00f54d0c2stERK11Si_00f54d0c 00f54d0c
