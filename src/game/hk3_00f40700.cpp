// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f40700 { char m_bool; hkBool_00f40700() {} hkBool_00f40700(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f40700 { int m_finishing; };
struct hkThreadMemory_00f40700 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f40700* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f40700 {  virtual ~hkBaseObject_00f40700() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f40700 : hkBaseObject_00f40700 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f40700() { m_referenceCount = 1; } 
    hkReferencedObject_00f40700(hkFinishLoadedObjectFlag_00f40700) {}
    virtual ~hkReferencedObject_00f40700() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f40700* b = static_cast<hkReferencedObject_00f40700*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f40700* b = static_cast<hkReferencedObject_00f40700*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f40700> struct hkArray_00f40700 { T_00f40700* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f40700() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f40700(hkFinishLoadedObjectFlag_00f40700) {}
  ~hkArray_00f40700() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f40700), 24); }
  T_00f40700& operator[](int i) { return m_data[i]; } const T_00f40700& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f40700* begin() { return m_data; }
  void pushBack(const T_00f40700& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f40700)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Wo_00f40700; struct Li_00f40700 { virtual ~Li_00f40700() {} }; struct En_00f40700 : hkReferencedObject_00f40700 { Wo_00f40700* m_8; void rl(Li_00f40700* l) __asm__("fn_00df2b08"); }; struct Rt_00f40700 { u32 x; }; struct Rx_00f40700 { u8 z; ~Rx_00f40700(); }; extern "C" void fn_00e0a6d0(void* r, Wo_00f40700* w, En_00f40700* e); struct Wo_00f40700 { void re(En_00f40700* e) { u32 b; fn_00e0a6d0(&b, this, e); } }; struct GP_00f40700 : hkReferencedObject_00f40700, Li_00f40700 { u8 m_12; En_00f40700* m_16; virtual ~GP_00f40700(); void cl(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); void operator delete(void* p) { TM->deallocateChunk(p, ((hkReferencedObject_00f40700*)p)->m_memSizeAndFlags, 20); } };
void GP_00f40700::cl() { if (m_16) { if (m_16->m_8) { m_16->m_8->re(m_16); if (m_12 & 4) m_16->rl(this); } m_16->removeReference(); m_16 = 0; } }
// as ._ZN11GP_00f407002clEv 00f40700
