// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f3b118 { char m_bool; hkBool_00f3b118() {} hkBool_00f3b118(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f3b118 { int m_finishing; };
struct hkThreadMemory_00f3b118 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f3b118* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f3b118 { hkBaseObject_00f3b118() { }  hkBaseObject_00f3b118(int) {} virtual ~hkBaseObject_00f3b118() ; virtual void __first_virtual(); };
struct hkReferencedObject_00f3b118 : hkBaseObject_00f3b118 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00f3b118() { m_referenceCount = 1; } hkReferencedObject_00f3b118(const hkReferencedObject_00f3b118&) { m_referenceCount = 1; }
    hkReferencedObject_00f3b118(hkFinishLoadedObjectFlag_00f3b118) {}
    virtual ~hkReferencedObject_00f3b118() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f3b118* b = static_cast<hkReferencedObject_00f3b118*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f3b118* b = static_cast<hkReferencedObject_00f3b118*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f3b118> struct hkArray_00f3b118 { T_00f3b118* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f3b118() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f3b118(hkFinishLoadedObjectFlag_00f3b118) {}
  ~hkArray_00f3b118() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f3b118), 24); }
  T_00f3b118& operator[](int i) { return m_data[i]; } const T_00f3b118& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f3b118* begin() { return m_data; }
  void pushBack(const T_00f3b118& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f3b118)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Fn_00f3b118 { Fn_00f3b118* nx; }; struct FL3_00f3b118 { Fn_00f3b118* h; int n; }; struct M3_00f3b118 { u32 z[10]; FL3_00f3b118 f[17]; void* al(int k, int s) { FL3_00f3b118* q = &f[k]; void* p = q->h; if (p) { q->n--; q->h = ((Fn_00f3b118*)p)->nx; } else p = sl(k, s); return p; } void* sl(int k, int s) __asm__("fn_00c8e418"); void* ac(int n, int c) __asm__("fn_00c8f588"); void dc(void* p, int n, int c) __asm__("fn_00c8f930"); }; extern __thread M3_00f3b118* tls_3 __asm__("hkThreadMemory__s_threadMemoryInstance"); extern "C" void fn_00c86d2c(void*, const void*, int); struct Hq_00f3b118 { u32* d; int cap; int hd; int tl; int n; Hq_00f3b118() : d(0), cap(0), hd(0), tl(0), n(0) {} static void* operator new(__SIZE_TYPE__) { return tls_3->al(2, 22); } void sc(int k) { u32* q = (u32*)tls_3->ac(k * 4, 24); if (d != 0) { if (n != 0) { const int t = tl; if (t <= hd) { const int e = cap - hd; fn_00c86d2c(q, d + hd, e * 4); fn_00c86d2c(q + e, d, t * 4); } else { fn_00c86d2c(q, d + hd, n * 4); } } hd = 0; tl = n; } if (cap != 0) tls_3->dc(d, cap * 4, 24); d = q; cap = k; } void rs(int k) { if (k > cap) { const int c2 = 2 * cap; sc(k < c2 ? c2 : k); } } }; struct Fg_00f3b118 { virtual void v0(); u32 z; u8 m_8; Fg_00f3b118(hkFinishLoadedObjectFlag_00f3b118 f) __asm__("fn_00f3bf74"); }; struct Bg_00f3b118 : Fg_00f3b118 { u32 y[9]; int m_48; u32 x[7]; Hq_00f3b118* m_80; Bg_00f3b118(hkFinishLoadedObjectFlag_00f3b118 f); virtual void v0(); };
Bg_00f3b118::Bg_00f3b118(hkFinishLoadedObjectFlag_00f3b118 f) : Fg_00f3b118(f) { if (f.m_finishing) { m_8 = 1; Hq_00f3b118* q = new Hq_00f3b118; m_80 = q; m_80->rs(m_48); } }
// as ._ZN11Bg_00f3b118C2E33hkFinishLoadedObjectFlag_00f3b118 00f3b118
