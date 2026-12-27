// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00de8ddc { char m_bool; hkBool_00de8ddc() {} hkBool_00de8ddc(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00de8ddc { int m_finishing; };
struct hkThreadMemory_00de8ddc { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00de8ddc* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00de8ddc {  virtual ~hkBaseObject_00de8ddc() {} virtual void __first_virtual(); };
struct hkReferencedObject_00de8ddc : hkBaseObject_00de8ddc {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00de8ddc() { m_referenceCount = 1; } 
    hkReferencedObject_00de8ddc(hkFinishLoadedObjectFlag_00de8ddc) {}
    virtual ~hkReferencedObject_00de8ddc() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00de8ddc* b = static_cast<hkReferencedObject_00de8ddc*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00de8ddc* b = static_cast<hkReferencedObject_00de8ddc*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00de8ddc> struct hkArray_00de8ddc { T_00de8ddc* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00de8ddc() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00de8ddc(hkFinishLoadedObjectFlag_00de8ddc) {}
  ~hkArray_00de8ddc() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00de8ddc), 24); }
  T_00de8ddc& operator[](int i) { return m_data[i]; } const T_00de8ddc& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00de8ddc* begin() { return m_data; }
  void pushBack(const T_00de8ddc& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00de8ddc)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00de8ddc { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Tf_00de8ddc { hkV_00de8ddc c[4]; }; struct Bo_00de8ddc { u32 z[2]; const Tf_00de8ddc* m_8; }; template <class T_00de8ddc> struct Pa_00de8ddc { T_00de8ddc p __attribute__((aligned(16))); void operator=(T_00de8ddc t) { p = t; } }; struct In_00de8ddc { Pa_00de8ddc<const Bo_00de8ddc*> a, b; Pa_00de8ddc<int> c; Pa_00de8ddc<void*> d; Pa_00de8ddc<void*> e; Tf_00de8ddc t; hkV_00de8ddc u[3]; }; struct GA_00de8ddc { u32 z[2]; void* m_8; u32 m_12[5]; hkV_00de8ddc m_32; hkV_00de8ddc m_48; void p(const Bo_00de8ddc& a, const Bo_00de8ddc& b, void* c, int& d); }; extern "C" void fn_00c89c3c(Tf_00de8ddc& o, const Tf_00de8ddc& a, const Tf_00de8ddc& b); extern "C" void fn_00eb0858(In_00de8ddc& i, void** a, void** b, u32* c, hkV_00de8ddc* d, hkV_00de8ddc* e, int& f);
void GA_00de8ddc::p(const Bo_00de8ddc& a, const Bo_00de8ddc& b, void* c, int& d) { In_00de8ddc i; i.a = &a; i.b = &b; i.c = 0; i.d = c; i.e = m_8; fn_00c89c3c(i.t, *a.m_8, *b.m_8); void* x; void* y; fn_00eb0858(i, &x, &y, m_12, &m_48, &m_32, d); }
// as ._ZN11GA_00de8ddc1pERK11Bo_00de8ddcS2_PvRi 00de8ddc
