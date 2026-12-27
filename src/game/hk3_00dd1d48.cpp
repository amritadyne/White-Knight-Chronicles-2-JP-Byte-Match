// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dd1d48 { char m_bool; hkBool_00dd1d48() {} hkBool_00dd1d48(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dd1d48 { int m_finishing; };
struct hkThreadMemory_00dd1d48 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dd1d48* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dd1d48 {  virtual ~hkBaseObject_00dd1d48() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dd1d48 : hkBaseObject_00dd1d48 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00dd1d48() { m_referenceCount = 1; } 
    hkReferencedObject_00dd1d48(hkFinishLoadedObjectFlag_00dd1d48) {}
    virtual ~hkReferencedObject_00dd1d48() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dd1d48* b = static_cast<hkReferencedObject_00dd1d48*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dd1d48* b = static_cast<hkReferencedObject_00dd1d48*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dd1d48> struct hkArray_00dd1d48 { T_00dd1d48* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dd1d48() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dd1d48(hkFinishLoadedObjectFlag_00dd1d48) {}
  ~hkArray_00dd1d48() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dd1d48), 24); }
  T_00dd1d48& operator[](int i) { return m_data[i]; } const T_00dd1d48& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dd1d48* begin() { return m_data; }
  void pushBack(const T_00dd1d48& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dd1d48)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00dd1d48 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Tf_00dd1d48 { hkV_00dd1d48 c[4]; void mul(const Tf_00dd1d48& a, const Tf_00dd1d48& b) __asm__("fn_00c89860"); }; struct Sh_00dd1d48 { u32 z[3]; int m_12; u32 y; const Sh_00dd1d48* m_20; u32 x[6]; Tf_00dd1d48 m_48; }; struct Cd_00dd1d48 { const Sh_00dd1d48* m_0; u32 m_4; const Tf_00dd1d48* m_8; const Cd_00dd1d48* m_12; Cd_00dd1d48(const Cd_00dd1d48* p, const Tf_00dd1d48* t) { m_12 = p; m_8 = t; } void ss(const Sh_00dd1d48* s, u32 k) { m_0 = s; m_4 = k; } }; struct In_00dd1d48; typedef void (*Fp)(const Cd_00dd1d48& a, const Cd_00dd1d48& b, const In_00dd1d48& i, void* o); struct Fe_00dd1d48 { Fp f0; Fp f1; Fp f2; Fp f3; Fp f4; }; struct Di_00dd1d48 { const Fe_00dd1d48* gp(int a, int b) const { return &m_2464[m_416[a][b]]; } u8 z[416]; u8 m_416[64][32]; Fe_00dd1d48 m_2464[4]; const Fe_00dd1d48& ge(int a, int b) const { return m_2464[m_416[a][b]]; } }; struct In_00dd1d48 { const Di_00dd1d48* m_0; }; struct CP_00dd1d48 { hkBool_00dd1d48 m_4; CP_00dd1d48() : m_4(false) {} virtual void a() = 0; virtual ~CP_00dd1d48() {} }; struct FC_00dd1d48 : CP_00dd1d48 { CP_00dd1d48* m_8; FC_00dd1d48(CP_00dd1d48* c) : m_8(c) {} virtual void a(); };
void f_00dd1d48(const Cd_00dd1d48& a, const Cd_00dd1d48& b, const In_00dd1d48& i, CP_00dd1d48* o) { const Sh_00dd1d48* s = b.m_0; FC_00dd1d48 l(o); Tf_00dd1d48 t; t.mul(*b.m_8, s->m_48); Cd_00dd1d48 d(&b, &t); d.ss(s->m_20, 0); i.m_0->ge(d.m_0->m_12, a.m_0->m_12).f1(d, a, i, &l); }
// as ._Z10f_00dd1d48RK11Cd_00dd1d48S1_RK11In_00dd1d48P11CP_00dd1d48 00dd1d48
