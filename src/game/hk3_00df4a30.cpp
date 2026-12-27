// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00df4a30 { char m_bool; hkBool_00df4a30() {} hkBool_00df4a30(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00df4a30 { int m_finishing; };
struct hkThreadMemory_00df4a30 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00df4a30* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00df4a30 { hkBaseObject_00df4a30() {} virtual ~hkBaseObject_00df4a30() {} virtual void __first_virtual(); };
struct hkReferencedObject_00df4a30 : hkBaseObject_00df4a30 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00df4a30() : m_referenceCount(1) {} 
    hkReferencedObject_00df4a30(hkFinishLoadedObjectFlag_00df4a30) {}
    virtual ~hkReferencedObject_00df4a30() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00df4a30* b = static_cast<hkReferencedObject_00df4a30*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00df4a30* b = static_cast<hkReferencedObject_00df4a30*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00df4a30> struct hkArray_00df4a30 { T_00df4a30* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00df4a30() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00df4a30(hkFinishLoadedObjectFlag_00df4a30) {}
  ~hkArray_00df4a30() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00df4a30), 24); }
  T_00df4a30& operator[](int i) { return m_data[i]; } const T_00df4a30& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00df4a30* begin() { return m_data; }
  void pushBack(const T_00df4a30& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00df4a30)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
enum Q2 { Q0_, Q1_, Q2_, Q3_ }; struct Bd_00df4a30 { u32 z[119]; float m_476; u32 y[3]; float m_492; }; struct Is_00df4a30 { u32 z[9]; u32 a:8; Q2 f22:2; Q2 f20:2; u32 p:6; Q2 f12:2; u32 lo:12; u32 y[8]; hkArray_00df4a30<Bd_00df4a30*> m_72; u8 g12() const { return f12; } u8 g20() const { return f20; } u8 g22() const { return f22; } }; struct En_00df4a30; struct Op_00df4a30 { u8 m_0; En_00df4a30* m_4; u32 z[2]; Op_00df4a30(En_00df4a30* e) : m_0(34), m_4(e) {} }; struct Wd_00df4a30 { u32 z[36]; int m_144; u32 y[7]; void* m_176; void q(const Op_00df4a30& o) __asm__("fn_00e05dc8"); }; extern "C" void fn_00e457e8(Wd_00df4a30* w, Is_00df4a30* i); extern "C" void fn_00e4217c(Wd_00df4a30* w, Is_00df4a30* i); struct En_00df4a30 { u32 z[2]; Wd_00df4a30* m_8; u32 y[47]; Is_00df4a30* m_200; void di(); }; void En_00df4a30::di() { if (m_8 && m_8->m_144) { m_8->q(Op_00df4a30(this)); return; } if (m_200 && m_200->g12()) { if (m_200->g20() || m_200->g22()) { void* o = m_8->m_176; m_8->m_176 = 0; m_200->f20 = Q0_; m_200->f22 = Q1_; fn_00e457e8(m_8, m_200); m_8->m_176 = o; } for (int i = 0; i < m_200->m_72.m_size; i++) { Bd_00df4a30* b = m_200->m_72[i]; b->m_492 = b->m_476 = 3.40282e+38f; } fn_00e4217c(m_8, m_200); } }
// as ._ZN11En_00df4a302diEv 00df4a30
