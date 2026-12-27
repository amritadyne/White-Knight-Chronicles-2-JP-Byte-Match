// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00de41b0 { char m_bool; hkBool_00de41b0() {} hkBool_00de41b0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00de41b0 { int m_finishing; };
struct hkThreadMemory_00de41b0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00de41b0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00de41b0 {  virtual ~hkBaseObject_00de41b0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00de41b0 : hkBaseObject_00de41b0 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00de41b0() { m_referenceCount = 1; } 
    hkReferencedObject_00de41b0(hkFinishLoadedObjectFlag_00de41b0) {}
    virtual ~hkReferencedObject_00de41b0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00de41b0* b = static_cast<hkReferencedObject_00de41b0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00de41b0* b = static_cast<hkReferencedObject_00de41b0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00de41b0> struct hkArray_00de41b0 { T_00de41b0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00de41b0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00de41b0(hkFinishLoadedObjectFlag_00de41b0) {}
  ~hkArray_00de41b0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00de41b0), 24); }
  T_00de41b0& operator[](int i) { return m_data[i]; } const T_00de41b0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00de41b0* begin() { return m_data; }
  void pushBack(const T_00de41b0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00de41b0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00de41b0 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Tf_00de41b0 { V4 q[4]; }; struct Aa_00de41b0 { hkV_00de41b0 a, b; }; struct Sh_00de41b0 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void x(const Tf_00de41b0& t, float r, Aa_00de41b0& o) const; }; struct TC_00de41b0 { u32 z[6]; const Sh_00de41b0* m_24; u32 y; float m_32; u32 w[3]; hkV_00de41b0 m_48; void g(const Tf_00de41b0& t, float r, Aa_00de41b0& o) const; }; static inline void cb(Aa_00de41b0& o, const Aa_00de41b0& b, const hkV_00de41b0& d) { V4 x = vec_add(b.a.q, d.q); V4 y = vec_add(b.b.q, d.q); o.a.q = vec_min(b.a.q, x); o.b.q = vec_max(b.b.q, y); }
void TC_00de41b0::g(const Tf_00de41b0& t, float r, Aa_00de41b0& o) const { Aa_00de41b0 b; const hkV_00de41b0& d = m_48; m_24->x(t, m_32 + r, b); cb(o, b, d); }
// as ._ZNK11TC_00de41b01gERK11Tf_00de41b0fR11Aa_00de41b0 00de41b0
