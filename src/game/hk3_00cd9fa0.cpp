// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cd9fa0 { char m_bool; hkBool_00cd9fa0() {} hkBool_00cd9fa0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cd9fa0 { int m_finishing; };
struct hkThreadMemory_00cd9fa0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cd9fa0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cd9fa0 {  virtual ~hkBaseObject_00cd9fa0() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cd9fa0 : hkBaseObject_00cd9fa0 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cd9fa0() { m_referenceCount = 1; } 
    hkReferencedObject_00cd9fa0(hkFinishLoadedObjectFlag_00cd9fa0) {}
    virtual ~hkReferencedObject_00cd9fa0() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cd9fa0* b = static_cast<hkReferencedObject_00cd9fa0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cd9fa0* b = static_cast<hkReferencedObject_00cd9fa0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cd9fa0> struct hkArray_00cd9fa0 { T_00cd9fa0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cd9fa0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cd9fa0(hkFinishLoadedObjectFlag_00cd9fa0) {}
  ~hkArray_00cd9fa0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cd9fa0), 24); }
  T_00cd9fa0& operator[](int i) { return m_data[i]; } const T_00cd9fa0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cd9fa0* begin() { return m_data; }
  void pushBack(const T_00cd9fa0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cd9fa0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Me_00cd9fa0 : hkBaseObject_00cd9fa0 { virtual void m0(); virtual void m1(); virtual void m2(); virtual void m3(); virtual void m4(); virtual void m5(); virtual void m6(); virtual void m7(); virtual void m8(); virtual void m9(); virtual void m10(); virtual void m11(); virtual void m12(); virtual void m13(); virtual int size(int n); }; extern Me_00cd9fa0* g_01557290;
struct SC_00cd9fa0 { virtual void s0(); virtual void s1(); virtual void s2(); virtual void s3(); virtual void s4(); virtual void s5(); virtual void add(int t, const char* n, const void* p, int s, int a); void a(const char* n, const void* p, int s, int al); };
void SC_00cd9fa0::a(const char* n, const void* p, int s, int al) { if (s > 0 && al == 0) al = g_01557290->size(s); add(1, n, p, s, al); }
// as ._ZN11SC_00cd9fa01aEPKcPKvii 00cd9fa0
