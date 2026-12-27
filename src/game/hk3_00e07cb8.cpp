// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e07cb8 { char m_bool; hkBool_00e07cb8() {} hkBool_00e07cb8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e07cb8 { int m_finishing; };
struct hkThreadMemory_00e07cb8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e07cb8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e07cb8 {  virtual ~hkBaseObject_00e07cb8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e07cb8 : hkBaseObject_00e07cb8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e07cb8() { m_referenceCount = 1; } 
    hkReferencedObject_00e07cb8(hkFinishLoadedObjectFlag_00e07cb8) {}
    virtual ~hkReferencedObject_00e07cb8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e07cb8* b = static_cast<hkReferencedObject_00e07cb8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e07cb8* b = static_cast<hkReferencedObject_00e07cb8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e07cb8> struct hkArray_00e07cb8 { T_00e07cb8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e07cb8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e07cb8(hkFinishLoadedObjectFlag_00e07cb8) {}
  ~hkArray_00e07cb8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e07cb8), 24); }
  T_00e07cb8& operator[](int i) { return m_data[i]; } const T_00e07cb8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e07cb8* begin() { return m_data; }
  void pushBack(const T_00e07cb8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e07cb8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00e07cb8 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Aa_00e07cb8 { hkV_00e07cb8 a, b; }; struct Pr_00e07cb8 { const char* a; const char* b; }; struct Pa_00e07cb8 { Pr_00e07cb8* d; int n; int c; Pa_00e07cb8() : d(0), n(0), c(0x80000000) {} ~Pa_00e07cb8() { if (c >= 0) TM->deallocateChunk(d, c * 8, 24); } }; struct Bp_00e07cb8 { virtual ~Bp_00e07cb8(); virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void qa(const Aa_00e07cb8& a, Pa_00e07cb8& o) const; }; struct Ow_00e07cb8 { u8 z[16]; signed char m_16; u8 y[7]; u8 m_24; }; struct Hn_00e07cb8 { u8 z[5]; signed char m_5; }; struct En_00e07cb8 { void rm() __asm__("fn_00df2d68"); }; struct Op_00e07cb8 { u8 t; Aa_00e07cb8* p; }; struct Oq_00e07cb8 { void ad(const Op_00e07cb8& o) __asm__("fn_00e3c820"); }; extern "C" void fn_00c86d2c(void* d, const void* s, int n); struct Wo_00e07cb8 { u32 z[21]; Bp_00e07cb8* m_84; u32 y[11]; Oq_00e07cb8* m_132; u32 x[2]; int m_144; void rm(const Aa_00e07cb8& a); };
static inline En_00e07cb8* ge(const Pr_00e07cb8& p) { const Hn_00e07cb8* h = (const Hn_00e07cb8*)p.b; Ow_00e07cb8* o = (Ow_00e07cb8*)((char*)h + h->m_5); if (o->m_24 == 1) return (En_00e07cb8*)((char*)o + o->m_16); return 0; }
void Wo_00e07cb8::rm(const Aa_00e07cb8& a) { if (m_144) { Op_00e07cb8 o; o.t = 32; o.p = (Aa_00e07cb8*)TM->allocateChunk(32, 4); fn_00c86d2c(o.p, &a, 32); m_132->ad(o); return; } Pa_00e07cb8 r; m_84->qa(a, r); for (int i = 0; i < r.n; i++) { En_00e07cb8* e = ge(r.d[i]); if (e) e->rm(); } }
// as ._ZN11Wo_00e07cb82rmERK11Aa_00e07cb8 00e07cb8
