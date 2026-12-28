// flags: -O3 -fno-strict-aliasing -fno-exceptions
// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>

typedef vector float V4;
struct hkBool_00e02e80 { char m_bool; hkBool_00e02e80() {} hkBool_00e02e80(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e02e80 { int m_finishing; };
struct hkThreadMemory_00e02e80 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e02e80* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e02e80 {  virtual ~hkBaseObject_00e02e80() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e02e80 : hkBaseObject_00e02e80 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e02e80() { m_referenceCount = 1; } 
    hkReferencedObject_00e02e80(hkFinishLoadedObjectFlag_00e02e80) {}
    virtual ~hkReferencedObject_00e02e80() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e02e80* b = static_cast<hkReferencedObject_00e02e80*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e02e80* b = static_cast<hkReferencedObject_00e02e80*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e02e80> struct hkArray_00e02e80 { T_00e02e80* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e02e80() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e02e80(hkFinishLoadedObjectFlag_00e02e80) {}
  ~hkArray_00e02e80() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e02e80), 24); }
  T_00e02e80& operator[](int i) { return m_data[i]; } const T_00e02e80& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e02e80* begin() { return m_data; }
  void pushBack(const T_00e02e80& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e02e80)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00e02e80 { V4 q;  float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
static inline void cc(hkV_00e02e80* a, const hkV_00e02e80* b) { a->q = b->q; } struct Ro_00e02e80 { hkV_00e02e80 c[3]; Ro_00e02e80& operator=(const Ro_00e02e80& o) { c[0] = o.c[0]; c[1] = o.c[1]; c[2] = o.c[2]; return *this; } }; struct Tf_00e02e80 { hkV_00e02e80 c[4]; void set(const Tf_00e02e80& o) { *(Ro_00e02e80*)this = *(const Ro_00e02e80*)&o; c[3] = o.c[3]; } }; static inline void st(Tf_00e02e80& a, const Tf_00e02e80& b) { a.set(b); } struct Aa_00e02e80 { hkV_00e02e80 a, b; }; struct Sh_00e02e80 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void x(const Tf_00e02e80& t, float r, Aa_00e02e80& o) const; }; struct Ci_00e02e80 { u32 z[8]; float m_32; }; struct Wd_00e02e80 { u32 z[29]; const Ci_00e02e80* m_116; }; struct SP_00e02e80 { u32 z[2]; Wd_00e02e80* m_8; u32 y; const Sh_00e02e80* m_16; u32 w[35]; Tf_00e02e80 m_160; void sb(const Aa_00e02e80& a) __asm__("fn_00e02198"); void p(const Tf_00e02e80& t); };
void SP_00e02e80::p(const Tf_00e02e80& t) { m_160.set(t); Aa_00e02e80 b; if (m_8) { m_16->x(t,  m_8->m_116->m_32 * 0.5f, b); sb(b); } }
