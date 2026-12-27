// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e0561c { char m_bool; hkBool_00e0561c() {} hkBool_00e0561c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e0561c { int m_finishing; };
struct hkThreadMemory_00e0561c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e0561c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e0561c {  virtual ~hkBaseObject_00e0561c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e0561c : hkBaseObject_00e0561c {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00e0561c() : m_referenceCount(1) {} 
    hkReferencedObject_00e0561c(hkFinishLoadedObjectFlag_00e0561c) {}
    virtual ~hkReferencedObject_00e0561c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e0561c* b = static_cast<hkReferencedObject_00e0561c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e0561c* b = static_cast<hkReferencedObject_00e0561c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e0561c> struct hkArray_00e0561c { T_00e0561c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e0561c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e0561c(hkFinishLoadedObjectFlag_00e0561c) {}
  ~hkArray_00e0561c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e0561c), 24); }
  T_00e0561c& operator[](int i) { return m_data[i]; } const T_00e0561c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e0561c* begin() { return m_data; }
  void pushBack(const T_00e0561c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e0561c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Pd_00e0561c { float f __attribute__((aligned(16))); void operator=(float x) { f = x; } }; struct SI_00e0561c { Pd_00e0561c s, e, d, i; SI_00e0561c(float a, float b, float c, float x) { s = a; e = b; d = c; i = x; } }; struct En_00e0561c; struct SM_00e0561c; struct Co_00e0561c { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void x(En_00e0561c& e, int n, SM_00e0561c& s, const SI_00e0561c& i, int a); u32 z[5]; float m_24; }; struct En_00e0561c { int a; }; struct SM_00e0561c { u32 z[2]; Co_00e0561c* m_8; void a(En_00e0561c& e, int n); }; static inline float iv(float d) { return d == 0.0f ? 0.0f : 1.0f / d; }
void SM_00e0561c::a(En_00e0561c& e, int n) { float t = m_8->m_24; float dt = t - t; SI_00e0561c i(t, t, dt, iv(dt)); m_8->x(e, n, *this, i, 1); }
// as ._ZN11SM_00e0561c1aER11En_00e0561ci 00e0561c
