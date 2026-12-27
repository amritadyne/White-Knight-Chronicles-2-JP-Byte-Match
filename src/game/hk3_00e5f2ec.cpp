// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e5f2ec { char m_bool; hkBool_00e5f2ec() {} hkBool_00e5f2ec(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e5f2ec { int m_finishing; };
struct hkThreadMemory_00e5f2ec { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e5f2ec* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e5f2ec {  virtual ~hkBaseObject_00e5f2ec() ; virtual void __first_virtual(); };
struct hkReferencedObject_00e5f2ec : hkBaseObject_00e5f2ec {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00e5f2ec() : m_referenceCount(1) {} 
    hkReferencedObject_00e5f2ec(hkFinishLoadedObjectFlag_00e5f2ec) {}
    virtual ~hkReferencedObject_00e5f2ec() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e5f2ec* b = static_cast<hkReferencedObject_00e5f2ec*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e5f2ec* b = static_cast<hkReferencedObject_00e5f2ec*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e5f2ec> struct hkArray_00e5f2ec { T_00e5f2ec* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e5f2ec() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e5f2ec(hkFinishLoadedObjectFlag_00e5f2ec) {}
  ~hkArray_00e5f2ec() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e5f2ec), 24); }
  T_00e5f2ec& operator[](int i) { return m_data[i]; } const T_00e5f2ec& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e5f2ec* begin() { return m_data; }
  void pushBack(const T_00e5f2ec& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e5f2ec)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct RO_00e5f2ec { u32 z; u32 y; void ar() const __asm__("fn_00c91ca4"); }; struct hkV_00e5f2ec { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
extern hkV_00e5f2ec lbl_01557230; struct E8_00e5f2ec { hkV_00e5f2ec a, b, c, d; RO_00e5f2ec* r[3]; hkBool_00e5f2ec f; E8_00e5f2ec() {} }; struct Aq_00e5f2ec { E8_00e5f2ec* d; int n; int c; E8_00e5f2ec& ex() { if (n == (c & 0x3fffffff)) fn_00c86620(this, 80); return d[n++]; } }; struct C3_00e5f2ec { u32 z[6]; Aq_00e5f2ec m_24; void ad(const hkV_00e5f2ec& a, const hkV_00e5f2ec& b, const hkV_00e5f2ec& c, RO_00e5f2ec* x, RO_00e5f2ec* y, RO_00e5f2ec* w); };
void C3_00e5f2ec::ad(const hkV_00e5f2ec& a, const hkV_00e5f2ec& b, const hkV_00e5f2ec& c, RO_00e5f2ec* x, RO_00e5f2ec* y, RO_00e5f2ec* w) { E8_00e5f2ec& e = m_24.ex(); e.a = a; e.b = b; e.c = c; e.r[0] = x; x->ar(); e.r[1] = y; y->ar(); e.r[2] = w; w->ar(); e.f = false; e.d = lbl_01557230; }
// as ._ZN11C3_00e5f2ec2adERK12hkV_00e5f2ecS2_S2_P11RO_00e5f2ecS4_S4_ 00e5f2ec
