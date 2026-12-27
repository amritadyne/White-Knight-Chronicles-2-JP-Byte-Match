// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dbf6ec { char m_bool; hkBool_00dbf6ec() {} hkBool_00dbf6ec(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dbf6ec { int m_finishing; };
struct hkThreadMemory_00dbf6ec { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dbf6ec* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dbf6ec { hkBaseObject_00dbf6ec() { }  hkBaseObject_00dbf6ec(int) {} virtual ~hkBaseObject_00dbf6ec() ; virtual void __first_virtual(); };
struct hkReferencedObject_00dbf6ec : hkBaseObject_00dbf6ec {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00dbf6ec() : m_referenceCount(1) {} hkReferencedObject_00dbf6ec(const hkReferencedObject_00dbf6ec&) { m_referenceCount = 1; }
    hkReferencedObject_00dbf6ec(hkFinishLoadedObjectFlag_00dbf6ec) {}
    virtual ~hkReferencedObject_00dbf6ec() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dbf6ec* b = static_cast<hkReferencedObject_00dbf6ec*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dbf6ec* b = static_cast<hkReferencedObject_00dbf6ec*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dbf6ec> struct hkArray_00dbf6ec { T_00dbf6ec* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dbf6ec() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dbf6ec(hkFinishLoadedObjectFlag_00dbf6ec) {}
  ~hkArray_00dbf6ec() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dbf6ec), 24); }
  T_00dbf6ec& operator[](int i) { return m_data[i]; } const T_00dbf6ec& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dbf6ec* begin() { return m_data; }
  void pushBack(const T_00dbf6ec& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dbf6ec)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct MSt_00dbf6ec { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt_00dbf6ec* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3_00dbf6ec { const char* n; u32 t; u32 w; }; struct E4_00dbf6ec { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt_00dbf6ec* s = tms; if (s->m_48 > s->m_16) { E3_00dbf6ec* e = (E3_00dbf6ec*)s->m_16; e->n = n; e->t = tb(); s->m_16 = (u32)(e + 1); } } static inline void tl(const char* n, const char* m) { MSt_00dbf6ec* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4_00dbf6ec* e = (E4_00dbf6ec*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } struct Bo_00dbf6ec; struct In_00dbf6ec; struct BC_00dbf6ec { hkBool_00dbf6ec m_4;  virtual void rs() { m_4 = false; } BC_00dbf6ec() { rs(); } virtual ~BC_00dbf6ec() { } virtual void ad(const Bo_00dbf6ec& a, const Bo_00dbf6ec& b); }; struct Fc_00dbf6ec : BC_00dbf6ec { Fc_00dbf6ec() { m_4.m_bool = 0; } virtual void ad(const Bo_00dbf6ec& a, const Bo_00dbf6ec& b); }; struct Fb_00dbf6ec : BC_00dbf6ec { BC_00dbf6ec& m_8; Fb_00dbf6ec(BC_00dbf6ec& c) : m_8(c) {  } virtual void ad(const Bo_00dbf6ec& a, const Bo_00dbf6ec& b); }; extern "C" void fn_00de82d4(const Bo_00dbf6ec& a, const Bo_00dbf6ec& b, const In_00dbf6ec& i, BC_00dbf6ec& c); extern "C" void fn_00db44d8(const Bo_00dbf6ec& a, const Bo_00dbf6ec& b, const In_00dbf6ec& i, BC_00dbf6ec& c); struct Ag_00dbf6ec { void gp(const Bo_00dbf6ec& a, const Bo_00dbf6ec& b, const In_00dbf6ec& i, BC_00dbf6ec& c); };
void Ag_00dbf6ec::gp(const Bo_00dbf6ec& a, const Bo_00dbf6ec& b, const In_00dbf6ec& i, BC_00dbf6ec& c) { tl("LtCvxList", "StcheckHull"); { Fc_00dbf6ec f; fn_00de82d4(a, b, i, f); if (f.m_4.m_bool) { tm("Stchildren"); Fb_00dbf6ec g(c); fn_00db44d8(b, a, i, g); } } tm("Et"); }
// as ._ZN11Ag_00dbf6ec2gpERK11Bo_00dbf6ecS2_RK11In_00dbf6ecR11BC_00dbf6ec 00dbf6ec
