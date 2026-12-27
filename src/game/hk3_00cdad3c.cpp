// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cdad3c { char m_bool; hkBool_00cdad3c() {} hkBool_00cdad3c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cdad3c { int m_finishing; };
struct hkThreadMemory_00cdad3c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cdad3c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cdad3c {  virtual ~hkBaseObject_00cdad3c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cdad3c : hkBaseObject_00cdad3c {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00cdad3c() : m_referenceCount(1) {} 
    hkReferencedObject_00cdad3c(hkFinishLoadedObjectFlag_00cdad3c) {}
    virtual ~hkReferencedObject_00cdad3c() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cdad3c* b = static_cast<hkReferencedObject_00cdad3c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cdad3c* b = static_cast<hkReferencedObject_00cdad3c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cdad3c> struct hkArray_00cdad3c { T_00cdad3c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cdad3c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cdad3c(hkFinishLoadedObjectFlag_00cdad3c) {}
  ~hkArray_00cdad3c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cdad3c), 24); }
  T_00cdad3c& operator[](int i) { return m_data[i]; } const T_00cdad3c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cdad3c* begin() { return m_data; }
  void pushBack(const T_00cdad3c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cdad3c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct P3_00cdad3c { void* a; int b; void* c; }; struct Ar_00cdad3c { P3_00cdad3c* d; int n; int c; void rs(int k) __asm__("fn_00c86620"); P3_00cdad3c& ex() { if (n == (c & 0x3fffffff)) rs(sizeof(P3_00cdad3c)); P3_00cdad3c& r = d[n]; n++; return r; } void pb(const P3_00cdad3c& v) { if (n == (c & 0x3fffffff)) rs(sizeof(P3_00cdad3c)); d[n++] = v; } }; struct Df_00cdad3c { u32 z[16]; Ar_00cdad3c m_64; }; struct TR_00cdad3c { u32 z[2]; Df_00cdad3c* m_8; void* m_12; int m_16; void a(void* a, int b, void* c); };
void TR_00cdad3c::a(void* a, int b, void* c) { P3_00cdad3c p; p.a = a; p.b = b; p.c = c; m_8->m_64.pb(p); m_12 = a; m_16 = b; }
// as ._ZN11TR_00cdad3c1aEPviS0_ 00cdad3c
