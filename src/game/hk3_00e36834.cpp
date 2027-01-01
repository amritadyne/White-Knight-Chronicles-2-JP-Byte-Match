// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e36834 { char m_bool; hkBool_00e36834() {} hkBool_00e36834(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e36834 { int m_finishing; };
struct hkThreadMemory_00e36834 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e36834* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e36834 {  virtual ~hkBaseObject_00e36834() ; virtual void __first_virtual(); };
struct hkReferencedObject_00e36834 : hkBaseObject_00e36834 {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00e36834() { m_referenceCount = 1; } hkReferencedObject_00e36834(const hkReferencedObject_00e36834&) { m_referenceCount = 1; }
    hkReferencedObject_00e36834(hkFinishLoadedObjectFlag_00e36834) {}
    virtual ~hkReferencedObject_00e36834() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e36834* b = static_cast<hkReferencedObject_00e36834*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e36834* b = static_cast<hkReferencedObject_00e36834*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e36834> struct hkArray_00e36834 { T_00e36834* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e36834() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e36834(hkFinishLoadedObjectFlag_00e36834) {}
  ~hkArray_00e36834() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e36834), 24); }
  T_00e36834& operator[](int i) { return m_data[i]; } const T_00e36834& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e36834* begin() { return m_data; }
  void pushBack(const T_00e36834& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e36834)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct MSt_00e36834 { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt_00e36834* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3_00e36834 { const char* n; u32 t; u32 w; }; struct E4_00e36834 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt_00e36834* s = tms; if (s->m_48 > s->m_16) { E3_00e36834* e = (E3_00e36834*)s->m_16; e->n = n; e->t = tb(); s->m_16 = (u32)(e + 1); } } static inline void tl(const char* n, const char* m) { MSt_00e36834* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4_00e36834* e = (E4_00e36834*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } struct JB_00e36834 { u32 q; }; struct Jb_00e36834 { u32 z[8]; void* m_32; void* m_36; int m_40; u8 m_44; }; struct JB0_00e36834 { u32 q; }; struct Xx_00e36834; extern "C" void fn_01056d74(void* s, int n, void* a, void* b, hkBool_00e36834* r); extern "C" int fn_00cb2340(void* q, const Jb_00e36834* a, const Jb_00e36834* b, int m);
int f_00e36834(Xx_00e36834** x, void* q, JB_00e36834& jj) { Jb_00e36834* j = (Jb_00e36834*)&jj; tl("LtIntegrate","StIntVel"); hkBool_00e36834 r; r = false; fn_01056d74((char*)*x + 512, j->m_40, j->m_32, j->m_36, &r); j->m_44 = r.m_bool; tm("lt"); return fn_00cb2340(q, (const Jb_00e36834*)&jj, (const Jb_00e36834*)&jj, 0); }
// as ._Z10f_00e36834PP11Xx_00e36834PvR11JB_00e36834 00e36834
