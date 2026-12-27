// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f271ac { char m_bool; hkBool_00f271ac() {} hkBool_00f271ac(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f271ac { int m_finishing; };
struct hkThreadMemory_00f271ac { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f271ac* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f271ac {  virtual ~hkBaseObject_00f271ac() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f271ac : hkBaseObject_00f271ac {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f271ac() { m_referenceCount = 1; } 
    hkReferencedObject_00f271ac(hkFinishLoadedObjectFlag_00f271ac) {}
    virtual ~hkReferencedObject_00f271ac() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f271ac* b = static_cast<hkReferencedObject_00f271ac*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f271ac* b = static_cast<hkReferencedObject_00f271ac*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f271ac> struct hkArray_00f271ac { T_00f271ac* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f271ac() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f271ac(hkFinishLoadedObjectFlag_00f271ac) {}
  ~hkArray_00f271ac() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f271ac), 24); }
  T_00f271ac& operator[](int i) { return m_data[i]; } const T_00f271ac& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f271ac* begin() { return m_data; }
  void pushBack(const T_00f271ac& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f271ac)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00f271ac { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
typedef __vector unsigned int U4; extern "C" const U4 lbl_0120e530[]; static inline V4 sp(float f) { union { V4 q; float f[4]; } u; u.f[0] = f; return vec_splat(u.q, 0); }
static inline bool le(const V4& a, const V4& b, float f, int k) { const V4 s = {-0.0f,-0.0f,-0.0f,-0.0f}; const V4 d = vec_andc(vec_sub(a, b), s); return vec_all_eq((__vector signed int)vec_or(lbl_0120e530[k], (U4)vec_cmpge(sp(f), d)), vec_splat_s32(-1)); }
struct En_00f271ac { u32 z[2]; u32 m_8; void ac() __asm__("fn_00df2d68"); }; struct MS_00f271ac { u32 z[6]; En_00f271ac* m_24; u32 y[5]; hkV_00f271ac m_48; void s(const hkV_00f271ac& v); };
void MS_00f271ac::s(const hkV_00f271ac& v) { hkV_00f271ac& p = m_48;  if (!le(v.q, p.q, 0.001f, 14)) { if (m_24 && m_24->m_8) m_24->ac(); } p.q = v.q; }
// as ._ZN11MS_00f271ac1sERK12hkV_00f271ac 00f271ac
