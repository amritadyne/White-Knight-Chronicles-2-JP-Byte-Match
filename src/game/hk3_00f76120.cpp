// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f76120 { char m_bool; hkBool_00f76120() {} hkBool_00f76120(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f76120 { int m_finishing; };
struct hkThreadMemory_00f76120 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f76120* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f76120 {  virtual ~hkBaseObject_00f76120() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f76120 : hkBaseObject_00f76120 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f76120() { m_referenceCount = 1; } 
    hkReferencedObject_00f76120(hkFinishLoadedObjectFlag_00f76120) {}
    virtual ~hkReferencedObject_00f76120() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f76120* b = static_cast<hkReferencedObject_00f76120*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f76120* b = static_cast<hkReferencedObject_00f76120*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f76120> struct hkArray_00f76120 { T_00f76120* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f76120() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f76120(hkFinishLoadedObjectFlag_00f76120) {}
  ~hkArray_00f76120() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f76120), 24); }
  T_00f76120& operator[](int i) { return m_data[i]; } const T_00f76120& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f76120* begin() { return m_data; }
  void pushBack(const T_00f76120& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f76120)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct An_00f76120 { u32 z[3]; float m_12; }; struct Bi_00f76120 { u32 z; const An_00f76120* m_4; }; struct DC_00f76120 { u32 z[2]; float m_8; u32 y[7]; const Bi_00f76120* m_40; u32 x[5]; float m_64; int m_68, m_72; int m_76; u32 w[11]; float m_124, m_128; void lt(float dt, float* o, int* l) const; };
void DC_00f76120::lt(float dt, float* o, int* l) const { const float du = m_40->m_4->m_12 - m_128 - m_124; if (du <= 0.0f) { *o = m_8; *l = 0; return; } *o = m_8 - m_124 + dt * m_64; *l = 0; if (*o > du) { *l = (int)(*o / du); if (m_76 > 0 && (u32)(*l + m_68) >= (u32)m_76) { *o = du; *l = m_76 - m_68 - 1; } else { *o -= du * *l; } } else if (*o < 0.0f) { *l = (int)(*o / du) - 1; if (m_76 > 0 && (u32)(m_72 - *l) >= (u32)(m_76 + 1)) { *o = 0.0f; *l = m_76 - m_72; } else { *o -= du * *l; } } *o += m_124; }
// as ._ZNK11DC_00f761202ltEfPfPi 00f76120
