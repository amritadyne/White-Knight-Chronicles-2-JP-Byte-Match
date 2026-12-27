// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d2393c { char m_bool; hkBool_00d2393c() {} hkBool_00d2393c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d2393c { int m_finishing; };
struct hkThreadMemory_00d2393c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d2393c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d2393c {  virtual ~hkBaseObject_00d2393c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d2393c : hkBaseObject_00d2393c {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d2393c() { m_referenceCount = 1; } 
    hkReferencedObject_00d2393c(hkFinishLoadedObjectFlag_00d2393c) {}
    virtual ~hkReferencedObject_00d2393c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d2393c* b = static_cast<hkReferencedObject_00d2393c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d2393c* b = static_cast<hkReferencedObject_00d2393c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d2393c> struct hkArray_00d2393c { T_00d2393c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d2393c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d2393c(hkFinishLoadedObjectFlag_00d2393c) {}
  ~hkArray_00d2393c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d2393c), 24); }
  T_00d2393c& operator[](int i) { return m_data[i]; } const T_00d2393c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d2393c* begin() { return m_data; }
  void pushBack(const T_00d2393c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d2393c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Ob_00d2393c { hkBool_00d2393c a; u8 z[11]; u32 y; }; struct Wr_00d2393c { u32 z[7]; int sv(void* a, const Ob_00d2393c& o) __asm__("fn_00d522b0"); void wr(void* a, void* p) __asm__("fn_00d344e0"); }; extern "C" { void fn_00d39630(Wr_00d2393c*); void fn_00d317d0(Ob_00d2393c*); void fn_00d37160(Wr_00d2393c*); }
void f_00d2393c(void* a, void* p) { Wr_00d2393c w; fn_00d39630(&w); Ob_00d2393c o; fn_00d317d0(&o); o.a = true; if (w.sv(a, o) != -1) w.wr(0, p); fn_00d37160(&w); }
// as ._Z10f_00d2393cPvS_ 00d2393c
