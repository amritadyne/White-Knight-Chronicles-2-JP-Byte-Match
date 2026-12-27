// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00c94bcc { char m_bool; hkBool_00c94bcc() {} hkBool_00c94bcc(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00c94bcc { int m_finishing; };
struct hkThreadMemory_00c94bcc { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00c94bcc* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00c94bcc {  virtual ~hkBaseObject_00c94bcc() {} virtual void __first_virtual(); };
struct hkReferencedObject_00c94bcc : hkBaseObject_00c94bcc {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00c94bcc() { m_referenceCount = 1; } 
    hkReferencedObject_00c94bcc(hkFinishLoadedObjectFlag_00c94bcc) {}
    virtual ~hkReferencedObject_00c94bcc() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00c94bcc* b = static_cast<hkReferencedObject_00c94bcc*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00c94bcc* b = static_cast<hkReferencedObject_00c94bcc*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00c94bcc> struct hkArray_00c94bcc { T_00c94bcc* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00c94bcc() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00c94bcc(hkFinishLoadedObjectFlag_00c94bcc) {}
  ~hkArray_00c94bcc() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00c94bcc), 24); }
  T_00c94bcc& operator[](int i) { return m_data[i]; } const T_00c94bcc& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00c94bcc* begin() { return m_data; }
  void pushBack(const T_00c94bcc& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00c94bcc)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Pt_00c94bcc { const char* n; u32 z; s16 m_8; s16 m_10; }; extern const Pt_00c94bcc g_01557528[]; struct Cl_00c94bcc { int gs() const __asm__("fn_00c92bb8"); }; enum Ty { T0_, T1_ = 40 }; struct En_00c94bcc { u8 m; operator Ty() const { return (Ty)m; } Ty v() const { return (Ty)m; } }; struct Cm_00c94bcc { u32 z; const Cl_00c94bcc* m_4; u32 y; En_00c94bcc m_12, m_13; s16 m_14; int sz() const; }; int Cm_00c94bcc::sz() const {  switch ((int)m_12) { case 1: case 2: case 3: case 4: case 5: case 6: case 7: case 8: case 9: case 10: case 11: case 12: case 13: case 14: case 15: case 16: case 17: case 18: case 20: case 21: case 22: case 26: case 27: case 28: case 29: case 30: case 32: case 33: return (m_14 ? m_14 : 1) * g_01557528[(int)m_12.m].m_8; case 24: case 31: return (m_14 ? m_14 : 1) * g_01557528[(int)m_13.m].m_8; case 25: return (m_14 ? m_14 : 1) * m_4->gs(); default: return -1; } }
// as ._ZNK11Cm_00c94bcc2szEv 00c94bcc
