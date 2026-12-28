// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_01014078_01014078 { char m_bool; hkBool_01014078_01014078() {} hkBool_01014078_01014078(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_01014078_01014078 { int m_finishing; };
struct hkThreadMemory_01014078_01014078 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_01014078_01014078* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_01014078_01014078 {  virtual ~hkBaseObject_01014078_01014078() {} virtual void __first_virtual(); };
struct hkReferencedObject_01014078_01014078 : hkBaseObject_01014078_01014078 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_01014078_01014078() { m_referenceCount = 1; } 
    hkReferencedObject_01014078_01014078(hkFinishLoadedObjectFlag_01014078_01014078) {}
    virtual ~hkReferencedObject_01014078_01014078() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_01014078_01014078* b = static_cast<hkReferencedObject_01014078_01014078*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_01014078_01014078* b = static_cast<hkReferencedObject_01014078_01014078*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_01014078_01014078> struct hkArray_01014078_01014078 { T_01014078_01014078* m_data; int m_size; int m_capacityAndFlags;
  hkArray_01014078_01014078() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_01014078_01014078(hkFinishLoadedObjectFlag_01014078_01014078) {}
  ~hkArray_01014078_01014078() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_01014078_01014078), 24); }
  T_01014078_01014078& operator[](int i) { return m_data[i]; } const T_01014078_01014078& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_01014078_01014078* begin() { return m_data; }
  void pushBack(const T_01014078_01014078& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_01014078_01014078)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Ky_01014078_01014078 { u8 a, b; u16 k; }; struct Ky8_01014078_01014078 { u8 a, b; u16 k; u32 z; }; struct MP_01014078_01014078 { Ky_01014078_01014078 e[8]; u8 c; u8 n; void st(u16 v) { for (int i = 0; i < n; i++) { if (e[i].k == 0xffff) { e[i].k = v; return; } } } };
extern "C" void fn_01014078(void*, u8* p, u16 v) { ((MP_01014078_01014078*)(p))->st(v); }
// as .fn_01014078 01014078
