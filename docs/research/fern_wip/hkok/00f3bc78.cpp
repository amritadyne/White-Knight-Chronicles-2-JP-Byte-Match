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
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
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
struct Fn { Fn* nx; }; struct FL3 { Fn* h; int n; }; struct M3 { u32 z[9]; int m_36; FL3 f[17]; void* al(int k, int s) { FL3* q = &f[k]; void* p = q->h; if (p) { q->n--; q->h = ((Fn*)p)->nx; } else p = sl(k, s); return p; } void fr(int k, void* p, int s) { FL3& q = f[k]; if (q.n < m_36) { q.n++; ((Fn*)p)->nx = q.h; q.h = (Fn*)p; } else fs(k, p, s); } void* sl(int k, int s) __asm__("fn_00c8e418"); void fs(int k, void* p, int s) __asm__("fn_00c8e590"); void* ac(int n, int c) __asm__("fn_00c8f588"); void dc(void* p, int n, int c) __asm__("fn_00c8f930"); }; extern __thread M3* tls_3 __asm__("hkThreadMemory__s_threadMemoryInstance"); extern "C" void fn_00c86d2c(void*, const void*, int); struct Hq { u32* d; int cap; int hd; int tl; int n; Hq() : d(0), cap(0), hd(0), tl(0), n(0) {} ~Hq() { if (cap) tls_3->dc(d, cap * 4, 24); } static void* operator new(__SIZE_TYPE__) { return tls_3->al(2, 22); } static void operator delete(void* p) { tls_3->fr(2, p, 22); } void sc(int k) { u32* q = (u32*)tls_3->ac(k * 4, 24); if (d != 0) { if (n != 0) { const int t = tl; if (t <= hd) { const int e = cap - hd; fn_00c86d2c(q, d + hd, e * 4); fn_00c86d2c(q + e, d, t * 4); } else { fn_00c86d2c(q, d + hd, n * 4); } } hd = 0; tl = n; } if (cap != 0) tls_3->dc(d, cap * 4, 24); d = q; cap = k; } void rs(int k) { if (k > cap) { const int c2 = 2 * cap; sc(k < c2 ? c2 : k); } } bool em() const { return n == 0; } void dq(u32& o) { o = d[hd++]; if (hd == cap) hd = 0; n--; } }; static inline V4 z4() { const V4 z = {0,0,0,0}; return z; } struct Fg : hkReferencedObject { u8 m_8; const char* m_12; void* m_16; hkArray<void*> m_20; Fg() __asm__("._ZN17hkpFirstPersonGunC2Ev"); virtual ~Fg(); }; struct Bg : Fg { float m_32, m_36, m_40, m_44; int m_48; V4 m_64; Hq* m_80; Bg(int n); virtual ~Bg(); };
Bg::Bg(int n) { m_32 = 0.2f; m_36 = 200.0f; m_40 = 50.0f; m_44 = 50.0f; m_48 = n; m_64 = z4(); m_8 = 1; m_12 = "BallGun"; Hq* q = new Hq; m_80 = q; m_80->rs(n); }
// as ._ZN2BgC1Ei 00f3bc78
