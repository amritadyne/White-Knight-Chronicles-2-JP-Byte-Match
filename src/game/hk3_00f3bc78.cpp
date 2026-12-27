// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f3bc78 { char m_bool; hkBool_00f3bc78() {} hkBool_00f3bc78(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f3bc78 { int m_finishing; };
struct hkThreadMemory_00f3bc78 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f3bc78* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f3bc78 { hkBaseObject_00f3bc78() {} virtual ~hkBaseObject_00f3bc78() ; virtual void __first_virtual(); };
struct hkReferencedObject_00f3bc78 : hkBaseObject_00f3bc78 {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00f3bc78() : m_referenceCount(1) {} hkReferencedObject_00f3bc78(const hkReferencedObject_00f3bc78&) { m_referenceCount = 1; }
    hkReferencedObject_00f3bc78(hkFinishLoadedObjectFlag_00f3bc78) {}
    virtual ~hkReferencedObject_00f3bc78() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f3bc78* b = static_cast<hkReferencedObject_00f3bc78*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f3bc78* b = static_cast<hkReferencedObject_00f3bc78*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f3bc78> struct hkArray_00f3bc78 { T_00f3bc78* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f3bc78() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f3bc78(hkFinishLoadedObjectFlag_00f3bc78) {}
  ~hkArray_00f3bc78() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f3bc78), 24); }
  T_00f3bc78& operator[](int i) { return m_data[i]; } const T_00f3bc78& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f3bc78* begin() { return m_data; }
  void pushBack(const T_00f3bc78& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f3bc78)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Fn_00f3bc78 { Fn_00f3bc78* nx; }; struct FL3_00f3bc78 { Fn_00f3bc78* h; int n; }; struct M3_00f3bc78 { u32 z[9]; int m_36; FL3_00f3bc78 f[17]; void* al(int k, int s) { FL3_00f3bc78* q = &f[k]; void* p = q->h; if (p) { q->n--; q->h = ((Fn_00f3bc78*)p)->nx; } else p = sl(k, s); return p; } void fr(int k, void* p, int s) { FL3_00f3bc78& q = f[k]; if (q.n < m_36) { q.n++; ((Fn_00f3bc78*)p)->nx = q.h; q.h = (Fn_00f3bc78*)p; } else fs(k, p, s); } void* sl(int k, int s) __asm__("fn_00c8e418"); void fs(int k, void* p, int s) __asm__("fn_00c8e590"); void* ac(int n, int c) __asm__("fn_00c8f588"); void dc(void* p, int n, int c) __asm__("fn_00c8f930"); }; extern __thread M3_00f3bc78* tls_3 __asm__("hkThreadMemory__s_threadMemoryInstance"); extern "C" void fn_00c86d2c(void*, const void*, int); struct Hq_00f3bc78 { u32* d; int cap; int hd; int tl; int n; Hq_00f3bc78() : d(0), cap(0), hd(0), tl(0), n(0) {} ~Hq_00f3bc78() { if (cap) tls_3->dc(d, cap * 4, 24); } static void* operator new(__SIZE_TYPE__) { return tls_3->al(2, 22); } static void operator delete(void* p) { tls_3->fr(2, p, 22); } void sc(int k) { u32* q = (u32*)tls_3->ac(k * 4, 24); if (d != 0) { if (n != 0) { const int t = tl; if (t <= hd) { const int e = cap - hd; fn_00c86d2c(q, d + hd, e * 4); fn_00c86d2c(q + e, d, t * 4); } else { fn_00c86d2c(q, d + hd, n * 4); } } hd = 0; tl = n; } if (cap != 0) tls_3->dc(d, cap * 4, 24); d = q; cap = k; } void rs(int k) { if (k > cap) { const int c2 = 2 * cap; sc(k < c2 ? c2 : k); } } bool em() const { return n == 0; } void dq(u32& o) { o = d[hd++]; if (hd == cap) hd = 0; n--; } }; static inline V4 z4() { const V4 z = {0,0,0,0}; return z; } struct Fg_00f3bc78 : hkReferencedObject_00f3bc78 { u8 m_8; const char* m_12; void* m_16; hkArray_00f3bc78<void*> m_20; Fg_00f3bc78() __asm__("._ZN17hkpFirstPersonGunC2Ev"); virtual ~Fg_00f3bc78(); }; struct Bg_00f3bc78 : Fg_00f3bc78 { float m_32, m_36, m_40, m_44; int m_48; V4 m_64; Hq_00f3bc78* m_80; Bg_00f3bc78(int n); virtual ~Bg_00f3bc78(); };
Bg_00f3bc78::Bg_00f3bc78(int n) { m_32 = 0.2f; m_36 = 200.0f; m_40 = 50.0f; m_44 = 50.0f; m_48 = n; m_64 = z4(); m_8 = 1; m_12 = "BallGun"; Hq_00f3bc78* q = new Hq_00f3bc78; m_80 = q; m_80->rs(n); }
// as ._ZN11Bg_00f3bc78C1Ei 00f3bc78
