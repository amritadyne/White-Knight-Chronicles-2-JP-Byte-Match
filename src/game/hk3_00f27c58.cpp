// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f27c58 { char m_bool; hkBool_00f27c58() {} hkBool_00f27c58(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f27c58 { int m_finishing; };
struct hkThreadMemory_00f27c58 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f27c58* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f27c58 { hkBaseObject_00f27c58() { }  hkBaseObject_00f27c58(int) {} virtual ~hkBaseObject_00f27c58() ; virtual void __first_virtual(); };
struct hkReferencedObject_00f27c58 : hkBaseObject_00f27c58 {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f27c58() : m_referenceCount(1) {} 
    hkReferencedObject_00f27c58(hkFinishLoadedObjectFlag_00f27c58) {}
    virtual ~hkReferencedObject_00f27c58() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f27c58* b = static_cast<hkReferencedObject_00f27c58*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f27c58* b = static_cast<hkReferencedObject_00f27c58*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f27c58> struct hkArray_00f27c58 { T_00f27c58* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f27c58() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f27c58(hkFinishLoadedObjectFlag_00f27c58) {}
  ~hkArray_00f27c58() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f27c58), 24); }
  T_00f27c58& operator[](int i) { return m_data[i]; } const T_00f27c58& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f27c58* begin() { return m_data; }
  void pushBack(const T_00f27c58& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f27c58)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00f27c58 { V4 q; }; static inline V4 z4() { V4 z = {0,0,0,0}; return z; } static inline V4 dt3(V4 a, V4 b) { V4 m = vec_madd(a, b, z4()); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); } static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } static inline V4 mk3(float a, float b, float c) { union { V4 q; float r[4]; } u; u.r[0] = a; u.r[1] = b; u.r[2] = c; u.r[3] = 0.0f; return u.q; } extern "C" void* fn_00c8f588_(int); struct En_00f27c58; struct Ph_00f27c58; template <class T_00f27c58> struct Hk_00f27c58 { T_00f27c58* d; int n; int cap; Hk_00f27c58() : d(0), n(0), cap(0x80000000) {} Hk_00f27c58& operator=(const Hk_00f27c58& a) { if (a.n > (cap & 0x3fffffff)) { if (cap >= 0) TM->deallocateChunk(d, (cap & 0x3fffffff) * sizeof(T_00f27c58), 24); d = (T_00f27c58*)TM->allocateChunk(a.n * sizeof(T_00f27c58), 24); cap = a.n | (cap & 0x40000000); } n = a.n; T_00f27c58* q = d; const T_00f27c58* s = a.d; const int k = n; for (int i = 0; i < k; i++) q[i] = s[i]; return *this; } }; struct Ac_00f27c58 { virtual void v0(); u16 m_4, m_6; void* z[2]; u32 m_16; const char* m_20; Ac_00f27c58(En_00f27c58* e, int k) __asm__("fn_01057164"); static void* operator new(__SIZE_TYPE__ n) { Ac_00f27c58* b = (Ac_00f27c58*)TM->allocateChunk(n, 42); b->m_4 = (u16)n; return b; } }; struct Ms_00f27c58 : Ac_00f27c58 { u32 y; En_00f27c58* w; hkV_00f27c58 m_32, m_48; float m_64, m_68, m_72, m_76; int m_80; Hk_00f27c58<void*> m_84; Ms_00f27c58(En_00f27c58* e) : Ac_00f27c58(e, 0), m_64(0.5f), m_68(0.3f), m_72(250.0f), m_76(0.95f) { m_32.q = z4(); m_48.q = z4(); m_80 = -1; } virtual void v0(); Ac_00f27c58* cl(const Hk_00f27c58<En_00f27c58*>& e, const Hk_00f27c58<Ph_00f27c58*>& p) const; };
Ac_00f27c58* Ms_00f27c58::cl(const Hk_00f27c58<En_00f27c58*>& e, const Hk_00f27c58<Ph_00f27c58*>& p) const { if (e.n != 1 || p.n != 0) return 0; En_00f27c58* const x = e.d[0]; Ms_00f27c58* a = new Ms_00f27c58(x); a->m_16 = m_16; a->m_32 = m_32; a->m_48 = m_48; a->m_20 = "hkpMouseSpringAction"; a->m_64 = m_64; a->m_68 = m_68; a->m_72 = m_72; a->m_76 = m_76; a->m_80 = m_80; a->m_84 = m_84; return a; }
// as ._ZNK11Ms_00f27c582clERK11Hk_00f27c58IP11En_00f27c58ERKS0_IP11Ph_00f27c58E 00f27c58
