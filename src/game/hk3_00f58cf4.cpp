// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f58cf4 { char m_bool; hkBool_00f58cf4() {} hkBool_00f58cf4(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f58cf4 { int m_finishing; };
struct hkThreadMemory_00f58cf4 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f58cf4* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f58cf4 {  virtual ~hkBaseObject_00f58cf4() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f58cf4 : hkBaseObject_00f58cf4 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f58cf4() { m_referenceCount = 1; } 
    hkReferencedObject_00f58cf4(hkFinishLoadedObjectFlag_00f58cf4) {}
    virtual ~hkReferencedObject_00f58cf4() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f58cf4* b = static_cast<hkReferencedObject_00f58cf4*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f58cf4* b = static_cast<hkReferencedObject_00f58cf4*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f58cf4> struct hkArray_00f58cf4 { T_00f58cf4* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f58cf4() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f58cf4(hkFinishLoadedObjectFlag_00f58cf4) {}
  ~hkArray_00f58cf4() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f58cf4), 24); }
  T_00f58cf4& operator[](int i) { return m_data[i]; } const T_00f58cf4& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f58cf4* begin() { return m_data; }
  void pushBack(const T_00f58cf4& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f58cf4)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00f58cf4 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Bs_00f58cf4 { u16 a, m_4x; }; struct TM2_00f58cf4 { void* al(int n, int c) __asm__("fn_01057264"); }; extern "C" void fn_01057344(void* t, const hkV_00f58cf4& a, const hkV_00f58cf4& b, float r, float s); extern const V4 g_n __asm__("lbl_012268b0");
void* f_00f58cf4(float w, float r) { hkV_00f58cf4 a; a.set(0.0f, 0.0f, w * 0.5f, 0.0f); hkV_00f58cf4 b; b.q = vec_xor(a.q, g_n); void* m = ((TM2_00f58cf4*)TM)->al(96, 40); ((hkReferencedObject_00f58cf4*)m)->m_memSizeAndFlags = 96; fn_01057344(m, a, b, r, 0.0f); return m; }
// as ._Z10f_00f58cf4ff 00f58cf4
