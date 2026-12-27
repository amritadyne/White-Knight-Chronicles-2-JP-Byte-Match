// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e611a8 { char m_bool; hkBool_00e611a8() {} hkBool_00e611a8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e611a8 { int m_finishing; };
struct hkThreadMemory_00e611a8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e611a8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e611a8 {  virtual ~hkBaseObject_00e611a8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e611a8 : hkBaseObject_00e611a8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e611a8() { m_referenceCount = 1; } 
    hkReferencedObject_00e611a8(hkFinishLoadedObjectFlag_00e611a8) {}
    virtual ~hkReferencedObject_00e611a8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e611a8* b = static_cast<hkReferencedObject_00e611a8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e611a8* b = static_cast<hkReferencedObject_00e611a8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e611a8> struct hkArray_00e611a8 { T_00e611a8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e611a8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e611a8(hkFinishLoadedObjectFlag_00e611a8) {}
  ~hkArray_00e611a8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e611a8), 24); }
  T_00e611a8& operator[](int i) { return m_data[i]; } const T_00e611a8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e611a8* begin() { return m_data; }
  void pushBack(const T_00e611a8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e611a8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00e611a8 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct E3_00e611a8 { hkV_00e611a8 a, b; float f; u32 y[3]; }; struct Ar_00e611a8 { E3_00e611a8* d; int n; int c; void rs(int k) __asm__("fn_00c86620"); E3_00e611a8& ex() { if (n == (c & 0x3fffffff)) rs(sizeof(E3_00e611a8)); E3_00e611a8& r = d[n]; n++; return r; } void pb(const E3_00e611a8& v) { if (n == (c & 0x3fffffff)) rs(sizeof(E3_00e611a8)); d[n] = v; n++; } }; struct CC_00e611a8 { u32 z[6]; Ar_00e611a8 m_24; void a(const hkV_00e611a8& a, const hkV_00e611a8& b, float f); };
void CC_00e611a8::a(const hkV_00e611a8& a, const hkV_00e611a8& b, float f) { E3_00e611a8& e = m_24.ex(); e.a.q = a.q; e.b.q = b.q; e.f = f; }
// as ._ZN11CC_00e611a81aERK12hkV_00e611a8S2_f 00e611a8
