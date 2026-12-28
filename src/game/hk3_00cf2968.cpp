// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cf2968_00cf2968 { char m_bool; hkBool_00cf2968_00cf2968() {} hkBool_00cf2968_00cf2968(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cf2968_00cf2968 { int m_finishing; };
struct hkThreadMemory_00cf2968_00cf2968 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cf2968_00cf2968* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cf2968_00cf2968 {  virtual ~hkBaseObject_00cf2968_00cf2968() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cf2968_00cf2968 : hkBaseObject_00cf2968_00cf2968 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cf2968_00cf2968() { m_referenceCount = 1; } 
    hkReferencedObject_00cf2968_00cf2968(hkFinishLoadedObjectFlag_00cf2968_00cf2968) {}
    virtual ~hkReferencedObject_00cf2968_00cf2968() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cf2968_00cf2968* b = static_cast<hkReferencedObject_00cf2968_00cf2968*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cf2968_00cf2968* b = static_cast<hkReferencedObject_00cf2968_00cf2968*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cf2968_00cf2968> struct hkArray_00cf2968_00cf2968 { T_00cf2968_00cf2968* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cf2968_00cf2968() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cf2968_00cf2968(hkFinishLoadedObjectFlag_00cf2968_00cf2968) {}
  ~hkArray_00cf2968_00cf2968() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cf2968_00cf2968), 24); }
  T_00cf2968_00cf2968& operator[](int i) { return m_data[i]; } const T_00cf2968_00cf2968& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cf2968_00cf2968* begin() { return m_data; }
  void pushBack(const T_00cf2968_00cf2968& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cf2968_00cf2968)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Mp_00cf2968_00cf2968 { u32 a[3]; void d() __asm__("fn_00cb8e40"); ~Mp_00cf2968_00cf2968() { d(); } }; struct Pr_00cf2968_00cf2968 { u32 a, b; }; struct Tr_00cf2968_00cf2968 : hkReferencedObject_00cf2968_00cf2968 { virtual ~Tr_00cf2968_00cf2968() {} virtual void t0(); void operator delete(void* p) { hkReferencedObject_00cf2968_00cf2968* b = static_cast<hkReferencedObject_00cf2968_00cf2968*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 22); } }; struct Bt_00cf2968_00cf2968 { hkArray_00cf2968_00cf2968<Pr_00cf2968_00cf2968> a; Mp_00cf2968_00cf2968 b;  }; extern "C" void fn_00c922e8(void*); static inline void rl(void* p) { fn_00c922e8(p); }
struct OT_00cf2968_00cf2968 : Tr_00cf2968_00cf2968 { hkReferencedObject_00cf2968_00cf2968* m_8; struct Bv_00cf2968_00cf2968 { hkArray_00cf2968_00cf2968<Pr_00cf2968_00cf2968> a; Mp_00cf2968_00cf2968 b; u32 y; Mp_00cf2968_00cf2968 c; } m_12; virtual ~OT_00cf2968_00cf2968(); virtual void o0(); };
OT_00cf2968_00cf2968::~OT_00cf2968_00cf2968() { rl(m_8); }
// as ._ZN20OT_00cf2968_00cf2968D0Ev 00cf2968
