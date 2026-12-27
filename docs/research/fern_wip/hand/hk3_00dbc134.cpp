// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dbc134 { char m_bool; hkBool_00dbc134() {} hkBool_00dbc134(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dbc134 { int m_finishing; };
struct hkThreadMemory_00dbc134 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dbc134* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dbc134 { hkBaseObject_00dbc134() {} virtual ~hkBaseObject_00dbc134() ; virtual void __first_virtual(); };
struct hkReferencedObject_00dbc134 : hkBaseObject_00dbc134 {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00dbc134() : m_referenceCount(1) {} 
    hkReferencedObject_00dbc134(hkFinishLoadedObjectFlag_00dbc134) {}
    virtual ~hkReferencedObject_00dbc134() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dbc134* b = static_cast<hkReferencedObject_00dbc134*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dbc134* b = static_cast<hkReferencedObject_00dbc134*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dbc134> struct hkArray_00dbc134 { T_00dbc134* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dbc134() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dbc134(hkFinishLoadedObjectFlag_00dbc134) {}
  ~hkArray_00dbc134() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dbc134), 24); }
  T_00dbc134& operator[](int i) { return m_data[i]; } const T_00dbc134& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dbc134* begin() { return m_data; }
  void pushBack(const T_00dbc134& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dbc134)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct M0_00dbc134 { hkArray_00dbc134<int> a; void dd(u32 a, void* b) __asm__("fn_00eb4f38"); void cc() __asm__("fn_00e7c0b8"); M0_00dbc134() { cc(); } }; struct M1_00dbc134 : M0_00dbc134 { }; struct Mf_00dbc134 : M1_00dbc134 { float m_12; Mf_00dbc134() {} }; struct CM_00dbc134 { u32 z[2]; u32 m_8; u8 y[36]; Mf_00dbc134 m_48; u8 x[56]; hkBool_00dbc134 m_120; u8 w; u16 m_122; void i(void* p); };
void CM_00dbc134::i(void* p) { m_48.dd(m_8, p); m_120 = 0; new (&m_48) Mf_00dbc134; m_122 = 25; __typeof__(m_48)& b915 = m_48; b915.m_12 = 0; }
// as ._ZN11CM_00dbc1341iEPv 00dbc134
