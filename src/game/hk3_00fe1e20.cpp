// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00fe1e20 { char m_bool; hkBool_00fe1e20() {} hkBool_00fe1e20(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00fe1e20 { int m_finishing; };
struct hkThreadMemory_00fe1e20 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00fe1e20* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00fe1e20 { hkBaseObject_00fe1e20() {} virtual ~hkBaseObject_00fe1e20() ; virtual void __first_virtual(); };
struct hkReferencedObject_00fe1e20 : hkBaseObject_00fe1e20 {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00fe1e20() : m_referenceCount(1) {} hkReferencedObject_00fe1e20(const hkReferencedObject_00fe1e20&) { m_referenceCount = 1; }
    hkReferencedObject_00fe1e20(hkFinishLoadedObjectFlag_00fe1e20) {}
    virtual ~hkReferencedObject_00fe1e20() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00fe1e20* b = static_cast<hkReferencedObject_00fe1e20*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00fe1e20* b = static_cast<hkReferencedObject_00fe1e20*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00fe1e20> struct hkArray_00fe1e20 { T_00fe1e20* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00fe1e20() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00fe1e20(hkFinishLoadedObjectFlag_00fe1e20) {}
  ~hkArray_00fe1e20() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00fe1e20), 24); }
  T_00fe1e20& operator[](int i) { return m_data[i]; } const T_00fe1e20& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00fe1e20* begin() { return m_data; }
  void pushBack(const T_00fe1e20& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00fe1e20)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct MSt_00fe1e20 { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt_00fe1e20* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3_00fe1e20 { const char* n; u32 t; u32 w; }; struct E4_00fe1e20 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt_00fe1e20* s = tms; if (s->m_48 > s->m_16) { E3_00fe1e20* e = (E3_00fe1e20*)s->m_16; e->n = n; e->t = tb(); s->m_16 = (u32)(e + 1); } } static inline void tl(const char* n, const char* m) { MSt_00fe1e20* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4_00fe1e20* e = (E4_00fe1e20*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } struct JB_00fe1e20 { u32 q; }; struct Jb_00fe1e20 { u32 z[6]; int m_24; void* m_28; void* m_32; u32* m_36; int m_40, m_44; u32 m_48, m_52; }; extern "C" void fn_00fd5f30(void* s, void* a, void* b, int c, int d, int e, u32* o); extern "C" int fn_010577c4(void* q, const Jb_00fe1e20* a, const Jb_00fe1e20* b, int m);
int f_00fe1e20(void* q, JB_00fe1e20& jj) { Jb_00fe1e20* j = (Jb_00fe1e20*)&jj; tm("TtCpuKdTreeFastBuild"); struct { u32 a, b; } s; u32 r; r = 0; s.a = j->m_48; s.b = j->m_52; fn_00fd5f30(&s, j->m_28, j->m_32, j->m_40, j->m_24, j->m_44, &r); *j->m_36 = r; tm("Et"); return fn_010577c4(q, (const Jb_00fe1e20*)&jj, (const Jb_00fe1e20*)&jj, 0); }
// as ._Z10f_00fe1e20PvR11JB_00fe1e20 00fe1e20
