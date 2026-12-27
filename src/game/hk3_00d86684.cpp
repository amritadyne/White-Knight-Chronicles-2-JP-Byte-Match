// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d86684 { char m_bool; hkBool_00d86684() {} hkBool_00d86684(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d86684 { int m_finishing; };
struct hkThreadMemory_00d86684 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d86684* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d86684 { hkBaseObject_00d86684() { }  hkBaseObject_00d86684(int) {} virtual ~hkBaseObject_00d86684() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d86684 : hkBaseObject_00d86684 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00d86684() { m_referenceCount = 1; } 
    hkReferencedObject_00d86684(hkFinishLoadedObjectFlag_00d86684) {}
    virtual ~hkReferencedObject_00d86684() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d86684* b = static_cast<hkReferencedObject_00d86684*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d86684* b = static_cast<hkReferencedObject_00d86684*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d86684> struct hkArray_00d86684 { T_00d86684* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d86684() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d86684(hkFinishLoadedObjectFlag_00d86684) {}
  ~hkArray_00d86684() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d86684), 24); }
  T_00d86684& operator[](int i) { return m_data[i]; } const T_00d86684& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d86684* begin() { return m_data; }
  void pushBack(const T_00d86684& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d86684)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct LS_00d86684 { char z[38]; u16 m_38; u32 y[10]; u32 m_80[8]; void d(u32 i); };
void LS_00d86684::d(u32 i) { u32 b = ~(1 << (i & 31)); u32 o = m_80[i >> 5]; u32 n = b & o; if (o != n) { m_80[i >> 5] = n; m_38++; } }
// as ._ZN11LS_00d866841dEj 00d86684
