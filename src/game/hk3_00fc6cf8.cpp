// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00fc6cf8 { char m_bool; hkBool_00fc6cf8() {} hkBool_00fc6cf8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00fc6cf8 { int m_finishing; };
struct hkThreadMemory_00fc6cf8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00fc6cf8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00fc6cf8 {  virtual ~hkBaseObject_00fc6cf8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00fc6cf8 : hkBaseObject_00fc6cf8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00fc6cf8() { m_referenceCount = 1; } 
    hkReferencedObject_00fc6cf8(hkFinishLoadedObjectFlag_00fc6cf8) {}
    virtual ~hkReferencedObject_00fc6cf8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00fc6cf8* b = static_cast<hkReferencedObject_00fc6cf8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00fc6cf8* b = static_cast<hkReferencedObject_00fc6cf8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00fc6cf8> struct hkArray_00fc6cf8 { T_00fc6cf8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00fc6cf8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00fc6cf8(hkFinishLoadedObjectFlag_00fc6cf8) {}
  ~hkArray_00fc6cf8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00fc6cf8), 24); }
  T_00fc6cf8& operator[](int i) { return m_data[i]; } const T_00fc6cf8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00fc6cf8* begin() { return m_data; }
  void pushBack(const T_00fc6cf8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00fc6cf8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00fc6cf8 { V4 q; }; static inline V4 dt3(V4 a, V4 b) { const V4 z = {0,0,0,0}; V4 m = vec_madd(a, b, z); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } struct Tq_00fc6cf8 { hkV_00fc6cf8 a, b, c; }; extern const hkV_00fc6cf8 g_01557280; struct Mo_00fc6cf8 { virtual void s0(); virtual void s1(); virtual void s2(); virtual void s3(); virtual void s4(); virtual void s5(); virtual void s6(); virtual void s7(); virtual void s8(); virtual void s9(); virtual void s10(); virtual void s11(); virtual void s12(); virtual void s13(); virtual void s14(); virtual void s15(); virtual void s16(); virtual void sl(const hkV_00fc6cf8& v); virtual void sa(const hkV_00fc6cf8& v); }; struct Mx_00fc6cf8 : Mo_00fc6cf8 { u32 z; }; struct Bd_00fc6cf8 { u32 z[56]; Mx_00fc6cf8 m_224; Mo_00fc6cf8* mo() { return &m_224; } void st(const hkV_00fc6cf8& p, const hkV_00fc6cf8& q) __asm__("fn_010575d4"); void ac() __asm__("fn_010571e4"); void sl(const hkV_00fc6cf8& v) { ac(); mo()->sl(v); } void sa(const hkV_00fc6cf8& v) { ac(); mo()->sa(v); } }; struct Sk_00fc6cf8 { u32 z[4]; int m_16; }; struct Ri_00fc6cf8 : hkReferencedObject_00fc6cf8 { hkArray_00fc6cf8<Bd_00fc6cf8*> m_8; hkArray_00fc6cf8<void*> m_20; hkArray_00fc6cf8<int> m_32; Sk_00fc6cf8* m_44; void sb(const Tq_00fc6cf8* t); }; void Ri_00fc6cf8::sb(const Tq_00fc6cf8* t) { const int n = m_44->m_16; for (int i = 0; i < n; i++) { const int k = m_32[i]; if (k >= 0) { Bd_00fc6cf8* b = m_8[k]; if (b) { b->st(t[i].a, t[i].b); b->sl(g_01557280); b->sa(g_01557280); } } } }
// as ._ZN11Ri_00fc6cf82sbEPK11Tq_00fc6cf8 00fc6cf8
