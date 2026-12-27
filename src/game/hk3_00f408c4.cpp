// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f408c4 { char m_bool; hkBool_00f408c4() {} hkBool_00f408c4(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f408c4 { int m_finishing; };
struct hkThreadMemory_00f408c4 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f408c4* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f408c4 {  virtual ~hkBaseObject_00f408c4() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f408c4 : hkBaseObject_00f408c4 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f408c4() { m_referenceCount = 1; } 
    hkReferencedObject_00f408c4(hkFinishLoadedObjectFlag_00f408c4) {}
    virtual ~hkReferencedObject_00f408c4() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f408c4* b = static_cast<hkReferencedObject_00f408c4*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f408c4* b = static_cast<hkReferencedObject_00f408c4*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f408c4> struct hkArray_00f408c4 { T_00f408c4* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f408c4() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f408c4(hkFinishLoadedObjectFlag_00f408c4) {}
  ~hkArray_00f408c4() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f408c4), 24); }
  T_00f408c4& operator[](int i) { return m_data[i]; } const T_00f408c4& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f408c4* begin() { return m_data; }
  void pushBack(const T_00f408c4& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f408c4)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct La_00f408c4 { virtual ~La_00f408c4() {} virtual void l0(); }; struct WO_00f408c4; struct RB_00f408c4 : hkReferencedObject_00f408c4 { WO_00f408c4* m_w; void removeListener(La_00f408c4* l) __asm__("fn_00df2b08"); }; struct WO_00f408c4 { hkBool_00f408c4 removeEntity(RB_00f408c4* b) __asm__("fn_00e0a6d0"); };
struct Fl_00f408c4 { s8 m; bool any(int k) const { return (m & k) != 0; } int get(int k) const { return m & k; } };
struct GP_00f408c4 : hkReferencedObject_00f408c4, La_00f408c4 { Fl_00f408c4 m_12; RB_00f408c4* m_16; virtual ~GP_00f408c4(); virtual void g0(); virtual void g1(); virtual void g2(); virtual void g3(); virtual void g4(); virtual void g5(); };
GP_00f408c4::~GP_00f408c4() { if (m_16) { if (m_16->m_w) { m_16->m_w->removeEntity(m_16); if (m_12.any(4)) m_16->removeListener(this); } m_16->removeReference(); m_16 = 0; } }
// as ._ZN11GP_00f408c4D1Ev 00f408c4
// as ._ZN11GP_00f408c4D2Ev 00f409a0
