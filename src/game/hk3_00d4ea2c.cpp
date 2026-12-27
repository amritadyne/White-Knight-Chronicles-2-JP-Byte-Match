// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d4ea2c { char m_bool; hkBool_00d4ea2c() {} hkBool_00d4ea2c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d4ea2c { int m_finishing; };
struct hkThreadMemory_00d4ea2c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d4ea2c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d4ea2c {  virtual ~hkBaseObject_00d4ea2c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d4ea2c : hkBaseObject_00d4ea2c {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d4ea2c() { m_referenceCount = 1; } 
    hkReferencedObject_00d4ea2c(hkFinishLoadedObjectFlag_00d4ea2c) {}
    virtual ~hkReferencedObject_00d4ea2c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d4ea2c* b = static_cast<hkReferencedObject_00d4ea2c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d4ea2c* b = static_cast<hkReferencedObject_00d4ea2c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d4ea2c> struct hkArray_00d4ea2c { T_00d4ea2c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d4ea2c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d4ea2c(hkFinishLoadedObjectFlag_00d4ea2c) {}
  ~hkArray_00d4ea2c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d4ea2c), 24); }
  T_00d4ea2c& operator[](int i) { return m_data[i]; } const T_00d4ea2c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d4ea2c* begin() { return m_data; }
  void pushBack(const T_00d4ea2c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d4ea2c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct X1_00d4ea2c { int a, b, c; u16 d; }; struct XW_00d4ea2c { u32 z[2]; X1_00d4ea2c* m_8; int a(void* x, void* y, const X1_00d4ea2c& c); }; extern "C" int fn_00d45638(X1_00d4ea2c* p, void* x, void* y, int a, int b);
int XW_00d4ea2c::a(void* x, void* y, const X1_00d4ea2c& c) { *m_8 = c; return fn_00d45638(m_8, x, y, 0, 0); }
// as ._ZN11XW_00d4ea2c1aEPvS0_RK11X1_00d4ea2c 00d4ea2c
