// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d7cf8c { char m_bool; hkBool_00d7cf8c() {} hkBool_00d7cf8c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d7cf8c { int m_finishing; };
struct hkThreadMemory_00d7cf8c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d7cf8c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d7cf8c {  virtual ~hkBaseObject_00d7cf8c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d7cf8c : hkBaseObject_00d7cf8c {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d7cf8c() { m_referenceCount = 1; } 
    hkReferencedObject_00d7cf8c(hkFinishLoadedObjectFlag_00d7cf8c) {}
    virtual ~hkReferencedObject_00d7cf8c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d7cf8c* b = static_cast<hkReferencedObject_00d7cf8c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d7cf8c* b = static_cast<hkReferencedObject_00d7cf8c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d7cf8c> struct hkArray_00d7cf8c { T_00d7cf8c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d7cf8c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d7cf8c(hkFinishLoadedObjectFlag_00d7cf8c) {}
  ~hkArray_00d7cf8c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d7cf8c), 24); }
  T_00d7cf8c& operator[](int i) { return m_data[i]; } const T_00d7cf8c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d7cf8c* begin() { return m_data; }
  void pushBack(const T_00d7cf8c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d7cf8c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct O_00d7cf8c { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void x(void* a, void* b, void* c); }; struct In_00d7cf8c { void* a; u32 z[3]; void* m_16; u32 y[7]; void* m_48; }; struct En_00d7cf8c { O_00d7cf8c* o; u32 z[3]; };
void* f_00d7cf8c(const In_00d7cf8c* i, void*, En_00d7cf8c* e) { e->o->x(i->a, i->m_16, i->m_48); return e + 1; }
// as ._Z10f_00d7cf8cPK11In_00d7cf8cPvP11En_00d7cf8c 00d7cf8c
