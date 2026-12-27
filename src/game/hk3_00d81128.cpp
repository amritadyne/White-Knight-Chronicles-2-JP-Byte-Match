// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d81128 { char m_bool; hkBool_00d81128() {} hkBool_00d81128(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d81128 { int m_finishing; };
struct hkThreadMemory_00d81128 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d81128* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d81128 {  virtual ~hkBaseObject_00d81128() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d81128 : hkBaseObject_00d81128 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d81128() { m_referenceCount = 1; } 
    hkReferencedObject_00d81128(hkFinishLoadedObjectFlag_00d81128) {}
    virtual ~hkReferencedObject_00d81128() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d81128* b = static_cast<hkReferencedObject_00d81128*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d81128* b = static_cast<hkReferencedObject_00d81128*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d81128> struct hkArray_00d81128 { T_00d81128* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d81128() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d81128(hkFinishLoadedObjectFlag_00d81128) {}
  ~hkArray_00d81128() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d81128), 24); }
  T_00d81128& operator[](int i) { return m_data[i]; } const T_00d81128& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d81128* begin() { return m_data; }
  void pushBack(const T_00d81128& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d81128)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00d81128 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct MSt_00d81128 { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt_00d81128* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3_00d81128 { const char* n; u32 t; u32 w; }; struct E4_00d81128 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt_00d81128* s = tms; E3_00d81128* e = (E3_00d81128*)s->m_16; if ((E3_00d81128*)s->m_48 > e) { e->n = n; e->t = tb(); s->m_16 = (u32)(e + 1); } } static inline void tl(const char* n, const char* m) { MSt_00d81128* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4_00d81128* e = (E4_00d81128*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } static inline float mx(float a, float b) { return __fsel(a - b, a, b); } static inline float mx2(float a, float b) { return a > b ? a : b; } struct Sh_00d81128 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual float mp(const hkV_00d81128& d) const; }; struct Ct_00d81128 { virtual void v0(); virtual void v1(); virtual int nc() const; virtual u32 fk() const; virtual u32 nk(u32 k) const; virtual void v5(); virtual const Sh_00d81128* cs(u32 k, char* b) const; }; struct Bs_00d81128 : hkReferencedObject_00d81128 { u32 m_8, m_12; }; struct Sc_00d81128 : Bs_00d81128, Ct_00d81128 { const Ct_00d81128* ct() const { return this; } float mp(const hkV_00d81128& d) const; };
float Sc_00d81128::mp(const hkV_00d81128& d) const { tm("TthkpShapeCollection::getMaximumProjection"); float r = -3.40282e+38f; char b[256] __attribute__((aligned(16))); u32 k = fk(); while (k != 0xffffffff) { const Sh_00d81128* s = cs(k, b); r = mx(r, s->mp(d)); k = nk(k); } tm("Et"); return r; }
// as ._ZNK11Sc_00d811282mpERK12hkV_00d81128 00d81128
