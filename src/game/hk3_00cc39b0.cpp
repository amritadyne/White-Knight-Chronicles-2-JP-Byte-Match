// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cc39b0 { char m_bool; hkBool_00cc39b0() {} hkBool_00cc39b0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cc39b0 { int m_finishing; };
struct hkThreadMemory_00cc39b0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cc39b0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cc39b0 { hkBaseObject_00cc39b0() { }  hkBaseObject_00cc39b0(int) {} virtual ~hkBaseObject_00cc39b0() ; virtual void __first_virtual(); };
struct hkReferencedObject_00cc39b0 : hkBaseObject_00cc39b0 {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00cc39b0() : m_referenceCount(1) {} 
    hkReferencedObject_00cc39b0(hkFinishLoadedObjectFlag_00cc39b0) {}
    virtual ~hkReferencedObject_00cc39b0() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cc39b0* b = static_cast<hkReferencedObject_00cc39b0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cc39b0* b = static_cast<hkReferencedObject_00cc39b0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cc39b0> struct hkArray_00cc39b0 { T_00cc39b0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cc39b0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cc39b0(hkFinishLoadedObjectFlag_00cc39b0) {}
  ~hkArray_00cc39b0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cc39b0), 24); }
  T_00cc39b0& operator[](int i) { return m_data[i]; } const T_00cc39b0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cc39b0* begin() { return m_data; }
  void pushBack(const T_00cc39b0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cc39b0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct P2_00cc39b0 { void* a; void* b; P2_00cc39b0() {} P2_00cc39b0(void* x, void* y) : a(x), b(y) {} }; struct Ar_00cc39b0 { P2_00cc39b0* d; int n; int c; void rs(int k) __asm__("fn_00c86620"); P2_00cc39b0& ex() { if (n == (c & 0x3fffffff)) rs(sizeof(P2_00cc39b0)); P2_00cc39b0& r = d[n]; n++; return r; } void pb(const P2_00cc39b0& v) { if (n == (c & 0x3fffffff)) rs(sizeof(P2_00cc39b0)); d[n++] = v; } }; struct TR_00cc39b0 { u32 z[2]; Ar_00cc39b0 m_8; void a(void* a, void* b); };
void TR_00cc39b0::a(void* a, void* b) { m_8.pb(P2_00cc39b0(a, b)); }
// as ._ZN11TR_00cc39b01aEPvS0_ 00cc39b0
