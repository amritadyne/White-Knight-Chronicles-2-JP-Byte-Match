// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dd3258 { char m_bool; hkBool_00dd3258() {} hkBool_00dd3258(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dd3258 { int m_finishing; };
struct hkThreadMemory_00dd3258 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dd3258* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dd3258 {  virtual ~hkBaseObject_00dd3258() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dd3258 : hkBaseObject_00dd3258 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00dd3258() { m_referenceCount = 1; } 
    hkReferencedObject_00dd3258(hkFinishLoadedObjectFlag_00dd3258) {}
    virtual ~hkReferencedObject_00dd3258() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dd3258* b = static_cast<hkReferencedObject_00dd3258*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dd3258* b = static_cast<hkReferencedObject_00dd3258*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dd3258> struct hkArray_00dd3258 { T_00dd3258* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dd3258() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dd3258(hkFinishLoadedObjectFlag_00dd3258) {}
  ~hkArray_00dd3258() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dd3258), 24); }
  T_00dd3258& operator[](int i) { return m_data[i]; } const T_00dd3258& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dd3258* begin() { return m_data; }
  void pushBack(const T_00dd3258& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dd3258)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00dd3258 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
extern const V4 g_01219a90; struct Cp_00dd3258 { hkV_00dd3258 p, n; void fl(const Cp_00dd3258& o) { const hkV_00dd3258& on = o.n; p.q = vec_madd(on.q, vec_splat(on.q, 3), o.p.q); n.q = vec_xor(on.q, g_01219a90); } }; struct Ev_00dd3258 { Cp_00dd3258 c; void* a; void* b; Ev_00dd3258() {} Ev_00dd3258(void* x, void* y) : a(x), b(y) {} }; struct Cl_00dd3258 { virtual ~Cl_00dd3258() {} virtual void c(const Ev_00dd3258& e); float m_4; }; struct FC_00dd3258 : Cl_00dd3258 { Cl_00dd3258* m_8; void a(const Ev_00dd3258& e); };
void FC_00dd3258::a(const Ev_00dd3258& e) { Ev_00dd3258 t(e.b, e.a); t.c.fl(e.c); m_8->c(t); m_4 = m_8->m_4; }
// as ._ZN11FC_00dd32581aERK11Ev_00dd3258 00dd3258
