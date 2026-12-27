// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e03230 { char m_bool; hkBool_00e03230() {} hkBool_00e03230(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e03230 { int m_finishing; };
struct hkThreadMemory_00e03230 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e03230* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e03230 {  virtual ~hkBaseObject_00e03230() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e03230 : hkBaseObject_00e03230 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e03230() { m_referenceCount = 1; } 
    hkReferencedObject_00e03230(hkFinishLoadedObjectFlag_00e03230) {}
    virtual ~hkReferencedObject_00e03230() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e03230* b = static_cast<hkReferencedObject_00e03230*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e03230* b = static_cast<hkReferencedObject_00e03230*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e03230> struct hkArray_00e03230 { T_00e03230* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e03230() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e03230(hkFinishLoadedObjectFlag_00e03230) {}
  ~hkArray_00e03230() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e03230), 24); }
  T_00e03230& operator[](int i) { return m_data[i]; } const T_00e03230& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e03230* begin() { return m_data; }
  void pushBack(const T_00e03230& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e03230)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00e03230 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Tf_00e03230 { hkV_00e03230 c[4]; }; struct Aa_00e03230 { hkV_00e03230 a, b; }; struct Sh_00e03230 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void x(const Tf_00e03230& t, float r, Aa_00e03230& o) const; }; struct Ci_00e03230 { u32 z[8]; float m_32; }; struct Wd_00e03230 { u32 z[29]; const Ci_00e03230* m_116; }; struct SP_00e03230 { u32 z[2]; Wd_00e03230* m_8; u32 y; const Sh_00e03230* m_16; u32 w[35]; Tf_00e03230 m_160; void sb(const Aa_00e03230& a) __asm__("fn_00e02198"); void p(const hkV_00e03230& v, float r); };
void SP_00e03230::p(const hkV_00e03230& v, float r) { Tf_00e03230& u = m_160; u.c[3].q = v.q; Aa_00e03230 b; if (m_8) { m_16->x(u, m_8->m_116->m_32 * 0.5f + r, b); sb(b); } }
// as ._ZN11SP_00e032301pERK12hkV_00e03230f 00e03230
