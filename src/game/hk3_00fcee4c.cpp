// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00fcee4c { char m_bool; hkBool_00fcee4c() {} hkBool_00fcee4c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00fcee4c { int m_finishing; };
struct hkThreadMemory_00fcee4c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00fcee4c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00fcee4c { hkBaseObject_00fcee4c() {} virtual ~hkBaseObject_00fcee4c() ; virtual void __first_virtual(); };
struct hkReferencedObject_00fcee4c : hkBaseObject_00fcee4c {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00fcee4c() { m_referenceCount = 1; } 
    hkReferencedObject_00fcee4c(hkFinishLoadedObjectFlag_00fcee4c) {}
    virtual ~hkReferencedObject_00fcee4c() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00fcee4c* b = static_cast<hkReferencedObject_00fcee4c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00fcee4c* b = static_cast<hkReferencedObject_00fcee4c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00fcee4c> struct hkArray_00fcee4c { T_00fcee4c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00fcee4c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00fcee4c(hkFinishLoadedObjectFlag_00fcee4c) {}
  ~hkArray_00fcee4c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00fcee4c), 24); }
  T_00fcee4c& operator[](int i) { return m_data[i]; } const T_00fcee4c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00fcee4c* begin() { return m_data; }
  void pushBack(const T_00fcee4c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00fcee4c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00fcee4c { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Tf_00fcee4c { hkV_00fcee4c c[4]; };typedef __vector unsigned int U4; extern "C" const U4 lbl_0120e530[]; static inline V4 sp(float f) { union { V4 q; float f[4]; } u; u.f[0] = f; return vec_splat(u.q, 0); }
static inline bool le(const V4& a, const V4& b, float f, int k) { const V4 s = {-0.0f,-0.0f,-0.0f,-0.0f}; const V4 d = vec_andc(vec_sub(a, b), s); return vec_all_eq((__vector signed int)vec_or(lbl_0120e530[k], (U4)vec_cmpge(sp(f), d)), vec_splat_s32(-1)); }
hkBool_00fcee4c f_00fcee4c(const Tf_00fcee4c& a, const Tf_00fcee4c& b, float f) { return le(a.c[0].q, b.c[0].q, f, 15) && le(a.c[1].q, b.c[1].q, f, 15) && le(a.c[2].q, b.c[2].q, f, 15) && le(a.c[3].q, b.c[3].q, f, 15); }
// as ._Z10f_00fcee4cRK11Tf_00fcee4cS1_f 00fcee4c
