// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f7c858 { char m_bool; hkBool_00f7c858() {} hkBool_00f7c858(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f7c858 { int m_finishing; };
struct hkThreadMemory_00f7c858 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f7c858* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f7c858 { hkBaseObject_00f7c858() {} virtual ~hkBaseObject_00f7c858() ; virtual void __first_virtual(); };
struct hkReferencedObject_00f7c858 : hkBaseObject_00f7c858 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00f7c858() : m_referenceCount(1) {} hkReferencedObject_00f7c858(const hkReferencedObject_00f7c858&) { m_referenceCount = 1; }
    hkReferencedObject_00f7c858(hkFinishLoadedObjectFlag_00f7c858) {}
    virtual ~hkReferencedObject_00f7c858() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f7c858* b = static_cast<hkReferencedObject_00f7c858*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f7c858* b = static_cast<hkReferencedObject_00f7c858*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f7c858> struct hkArray_00f7c858 { T_00f7c858* m_data; u32 m_size; int m_capacityAndFlags;
  hkArray_00f7c858() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f7c858(hkFinishLoadedObjectFlag_00f7c858) {}
  ~hkArray_00f7c858() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f7c858), 24); }
  T_00f7c858& operator[](int i) { return m_data[i]; } const T_00f7c858& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f7c858* begin() { return m_data; }
  void pushBack(const T_00f7c858& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f7c858)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
template <class T_00f7c858> static inline void mb(T_00f7c858* d, int m) { for (int i = m; 0 < i; i--) d[i] = d[i - 1]; } template <class T_00f7c858> static inline void mb(T_00f7c858* d, const T_00f7c858* s, int m) { s += m; d += m; for (int i = m; i > 0; i--) { d--; s--; *d = *s; } } extern "C" void fn_010571c4(void*, int, int); template <class T_00f7c858> struct Hk_00f7c858 { T_00f7c858* d; int n; int cap; T_00f7c858& operator[](int i) const { return d[i]; } void rs(int k) { const int o = cap & 0x3fffffff; if (k > o) { int c2 = 2; c2 *= o; fn_010571c4(this, k < c2 ? c2 : k, sizeof(T_00f7c858)); } } void in0(T_00f7c858 t) { const int m = n; u32 k = m; k += 1; rs(k); mb(d, m); d[0] = t; n = k; } }; struct Mh_00f7c858 { u32 z; s16* m_4; hkBool_00f7c858 fc(s16 v, s16 e, Hk_00f7c858<s16>& o) const; };
hkBool_00f7c858 Mh_00f7c858::fc(s16 v, s16 e, Hk_00f7c858<s16>& o) const { s16 c = e; while (0 < c && c != v) { o.in0(c); c = m_4[c]; } o.in0(v); return !(c < 0); }
// as ._ZNK11Mh_00f7c8582fcEssR11Hk_00f7c858IsE 00f7c858
