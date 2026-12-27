// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cde030 { char m_bool; hkBool_00cde030() {} hkBool_00cde030(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cde030 { int m_finishing; };
struct hkThreadMemory_00cde030 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cde030* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cde030 { hkBaseObject_00cde030() { }  hkBaseObject_00cde030(int) {} virtual ~hkBaseObject_00cde030() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cde030 : hkBaseObject_00cde030 {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cde030() { m_referenceCount = 1; } hkReferencedObject_00cde030(const hkReferencedObject_00cde030&) { m_referenceCount = 1; }
    hkReferencedObject_00cde030(hkFinishLoadedObjectFlag_00cde030) {}
    virtual ~hkReferencedObject_00cde030() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cde030* b = static_cast<hkReferencedObject_00cde030*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cde030* b = static_cast<hkReferencedObject_00cde030*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cde030> struct hkArray_00cde030 { T_00cde030* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cde030() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cde030(hkFinishLoadedObjectFlag_00cde030) {}
  ~hkArray_00cde030() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cde030), 24); }
  T_00cde030& operator[](int i) { return m_data[i]; } const T_00cde030& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cde030* begin() { return m_data; }
  void pushBack(const T_00cde030& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cde030)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
enum Rs { OK_, FAIL_ }; extern "C" { void fn_00c922e8(const void*); void fn_00d11a14(void*, int); void* fn_00c8fe78(void*, int, int); void fn_00c86b30(void*, int, int); } struct Ar0_00cde030 { void rm(int s) __asm__("fn_00c86620"); void re(int k, int s) __asm__("fn_00c86700"); }; template <class T_00cde030> struct Aq_00cde030 : Ar0_00cde030 { T_00cde030* d; int n; int c; int cp() const { return c & 0x3fffffff; } void pb(T_00cde030 t) { if (n == cp()) rm(sizeof(T_00cde030)); d[n++] = t; } void ss(int k, T_00cde030 v) { const int o = n; if (k > o) { if (k > cp()) { int q = 2 * cp(); if (k >= q) q = k; re(q, sizeof(T_00cde030)); } for (int i = o; i < k; i++) d[i] = v; } n = k; } }; struct St_00cde030 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual int rd(void* p, int n); virtual void o6(); virtual void o7(); virtual void o8(); virtual void o9(); virtual hkBool_00cde030 ts() const; virtual void sk(int a, int b); virtual int te() const; }; struct Dt_00cde030 { u32 z[13]; Aq_00cde030<void*> m_52;  }; struct Hd_00cde030 { u32 m_0, m_4, m_8; int m_12; int m_16, m_20; u32 z[4]; char m_40[16]; u32 y[2];  }; struct Se_00cde030 { u32 z[9]; int m_36, m_40, m_44; }; struct Rf_00cde030 { void* p; void st() { if (p) fn_00c922e8(p); p = 0; } }; struct Pr_00cde030 { virtual ~Pr_00cde030(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void o8(); virtual void o9(); virtual void o10(); virtual void sv(const char* v); u32 z[5]; Dt_00cde030* m_24; Hd_00cde030* m_28; Se_00cde030* m_32; Aq_00cde030<void*> m_36; u32 y[16]; int m_112; u32 x[2]; Rf_00cde030 m_124; Rs lh(St_00cde030* s, void* b); Rs ls(St_00cde030* s, void* b); }; Rs Pr_00cde030::ls(St_00cde030* s, void* b) { m_124.st(); fn_00d11a14(m_24, 0); if (!b) { b = fn_00c8fe78(TM, m_28->m_20 * 48, 5); m_24->m_52.pb(b); } const int n = m_28->m_20 * 48; if (s->rd(b, n) == n) { m_32 = (Se_00cde030*)b; m_36.ss(m_28->m_20, 0); if (m_28->m_12 <= 3) { const int k = m_28->m_20; Se_00cde030* p = m_32; for (int i = 0; i < k; i++) { Se_00cde030& q = p[i]; q.m_40 = q.m_36 = q.m_44 = q.m_40; } } return OK_; } return FAIL_; }
// as ._ZN11Pr_00cde0302lsEP11St_00cde030Pv 00cde030
