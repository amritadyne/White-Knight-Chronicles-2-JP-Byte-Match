// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() { }  hkBaseObject(int) {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject* b = static_cast<hkReferencedObject*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T> struct hkArray { T* m_data; int m_size; int m_capacityAndFlags;
  hkArray() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray(hkFinishLoadedObjectFlag) {}
  ~hkArray() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), 24); }
  T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T* begin() { return m_data; }
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
enum Rs { OK_, FAIL_ }; extern "C" { void fn_00c922e8(const void*); void fn_00d11a14(void*, int); void* fn_00c8fe78(void*, int, int); void fn_00c86b30(void*, int, int); } struct Ar0 { void rm(int s) __asm__("fn_00c86620"); void re(int k, int s) __asm__("fn_00c86700"); }; template <class T> struct Aq : Ar0 { T* d; int n; int c; int cp() const { return c & 0x3fffffff; } void pb(T t) { if (n == cp()) rm(sizeof(T)); d[n++] = t; } void ss(int k, T v) { const int o = n; if (k > o) { if (k > cp()) { int q = 2 * cp(); if (k >= q) q = k; re(q, sizeof(T)); } for (int i = o; i < k; i++) d[i] = v; } n = k; } }; struct St { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual int rd(void* p, int n); virtual void o6(); virtual void o7(); virtual void o8(); virtual void o9(); virtual hkBool ts() const; virtual void sk(int a, int b); virtual int te() const; }; struct Dt { u32 z[13]; Aq<void*> m_52;  }; struct Hd { u32 m_0, m_4, m_8; int m_12; int m_16, m_20; u32 z[4]; char m_40[16]; u32 y[2];  }; struct Se { u32 z[9]; int m_36, m_40, m_44; }; struct Rf { void* p; void st() { if (p) fn_00c922e8(p); p = 0; } }; struct Pr { virtual ~Pr(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void o8(); virtual void o9(); virtual void o10(); virtual void sv(const char* v); u32 z[5]; Dt* m_24; Hd* m_28; Se* m_32; Aq<void*> m_36; u32 y[16]; int m_112; u32 x[2]; Rf m_124; Rs lh(St* s, void* b); Rs ls(St* s, void* b); }; Rs Pr::ls(St* s, void* b) { m_124.st(); fn_00d11a14(m_24, 0); if (!b) { b = fn_00c8fe78(TM, m_28->m_20 * 48, 5); m_24->m_52.pb(b); } const int n = m_28->m_20 * 48; if (s->rd(b, n) == n) { m_32 = (Se*)b; m_36.ss(m_28->m_20, 0); if (m_28->m_12 <= 3) { const int k = m_28->m_20; Se* p = m_32; for (int i = 0; i < k; i++) { Se& q = p[i]; q.m_40 = q.m_36 = q.m_44 = q.m_40; } } return OK_; } return FAIL_; }
// as ._ZN2Pr2lsEP2StPv 00cde030
