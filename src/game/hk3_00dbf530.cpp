// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dbf530 { char m_bool; hkBool_00dbf530() {} hkBool_00dbf530(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dbf530 { int m_finishing; };
struct hkThreadMemory_00dbf530 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dbf530* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dbf530 {  virtual ~hkBaseObject_00dbf530() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dbf530 : hkBaseObject_00dbf530 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00dbf530() { m_referenceCount = 1; } 
    hkReferencedObject_00dbf530(hkFinishLoadedObjectFlag_00dbf530) {}
    virtual ~hkReferencedObject_00dbf530() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dbf530* b = static_cast<hkReferencedObject_00dbf530*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dbf530* b = static_cast<hkReferencedObject_00dbf530*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dbf530> struct hkArray_00dbf530 { T_00dbf530* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dbf530() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dbf530(hkFinishLoadedObjectFlag_00dbf530) {}
  ~hkArray_00dbf530() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dbf530), 24); }
  T_00dbf530& operator[](int i) { return m_data[i]; } const T_00dbf530& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dbf530* begin() { return m_data; }
  void pushBack(const T_00dbf530& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dbf530)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct MSt_00dbf530 { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt_00dbf530* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3_00dbf530 { const char* n; u32 t; u32 w; }; struct E4_00dbf530 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt_00dbf530* s = tms; if (s->m_48 > s->m_16) { E3_00dbf530* e = (E3_00dbf530*)s->m_16; e->n = n; e->t = tb(); s->m_16 = (u32)(e + 1); } } static inline void tl(const char* n, const char* m) { MSt_00dbf530* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4_00dbf530* e = (E4_00dbf530*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } struct Bo_00dbf530; struct In_00dbf530; struct BC_00dbf530 { hkBool_00dbf530 m_4;  virtual void rs() { m_4 = false; } BC_00dbf530() { rs(); } virtual ~BC_00dbf530() { } virtual void ad(const Bo_00dbf530& a, const Bo_00dbf530& b); }; struct Fc_00dbf530 : BC_00dbf530 { Fc_00dbf530() { m_4.m_bool = 0; } virtual void ad(const Bo_00dbf530& a, const Bo_00dbf530& b); }; struct Fb_00dbf530 : BC_00dbf530 { BC_00dbf530& m_8; Fb_00dbf530(BC_00dbf530& c) : m_8(c) {  } virtual void ad(const Bo_00dbf530& a, const Bo_00dbf530& b); }; extern "C" void fn_00de82d4(const Bo_00dbf530& a, const Bo_00dbf530& b, const In_00dbf530& i, BC_00dbf530& c); extern "C" void fn_00db44d8(const Bo_00dbf530& a, const Bo_00dbf530& b, const In_00dbf530& i, BC_00dbf530& c); static inline void st(const Bo_00dbf530& a, const Bo_00dbf530& b, const In_00dbf530& i, BC_00dbf530& c) { tl("LtCvxList", "StcheckHull"); { Fc_00dbf530 f; fn_00de82d4(a, b, i, f); if (f.m_4.m_bool) { tm("Stchildren"); Fb_00dbf530 g(c); fn_00db44d8(b, a, i, g); } } tm("lt"); }
void f_00dbf530(const Bo_00dbf530& a, const Bo_00dbf530& b, const In_00dbf530& i, BC_00dbf530& c) { Fb_00dbf530 g(c); st(b, a, i, g); }
// as ._Z10f_00dbf530RK11Bo_00dbf530S1_RK11In_00dbf530R11BC_00dbf530 00dbf530
