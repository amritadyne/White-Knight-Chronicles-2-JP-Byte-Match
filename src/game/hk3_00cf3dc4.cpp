// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cf3dc4 { char m_bool; hkBool_00cf3dc4() {} hkBool_00cf3dc4(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cf3dc4 { int m_finishing; };
struct hkThreadMemory_00cf3dc4 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cf3dc4* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cf3dc4 { hkBaseObject_00cf3dc4() { }  hkBaseObject_00cf3dc4(int) {} virtual ~hkBaseObject_00cf3dc4() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cf3dc4 : hkBaseObject_00cf3dc4 {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00cf3dc4() { m_referenceCount = 1; } 
    hkReferencedObject_00cf3dc4(hkFinishLoadedObjectFlag_00cf3dc4) {}
    virtual ~hkReferencedObject_00cf3dc4() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cf3dc4* b = static_cast<hkReferencedObject_00cf3dc4*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cf3dc4* b = static_cast<hkReferencedObject_00cf3dc4*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cf3dc4> struct hkArray_00cf3dc4 { T_00cf3dc4* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cf3dc4() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cf3dc4(hkFinishLoadedObjectFlag_00cf3dc4) {}
  ~hkArray_00cf3dc4() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cf3dc4), 24); }
  T_00cf3dc4& operator[](int i) { return m_data[i]; } const T_00cf3dc4& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cf3dc4* begin() { return m_data; }
  void pushBack(const T_00cf3dc4& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cf3dc4)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct RO_00cf3dc4 : hkBaseObject_00cf3dc4 { u16 sz, refs; RO_00cf3dc4() { refs = 1; } virtual ~RO_00cf3dc4() {} virtual void k(); void operator delete(void* p) { TM->deallocateChunk(p, ((RO_00cf3dc4*)p)->sz, 22); } }; struct It_00cf3dc4; struct Mx_00cf3dc4; struct Mp_00cf3dc4 { u32 z[4]; It_00cf3dc4* b() const __asm__("fn_01056aa4"); Mx_00cf3dc4* v(It_00cf3dc4* i) const __asm__("fn_01056ab4"); It_00cf3dc4* nx(It_00cf3dc4* i) const __asm__("fn_01056ac4"); hkBool_00cf3dc4 ok(It_00cf3dc4* i) const __asm__("fn_01056ad4"); void cl() __asm__("fn_01056b04"); void ds() __asm__("fn_01056ae4"); ~Mp_00cf3dc4() { ds(); } }; struct VR_00cf3dc4 : RO_00cf3dc4 { hkArray_00cf3dc4<void*> m_8; Mp_00cf3dc4 m_20; virtual ~VR_00cf3dc4(); virtual void a0(); }; extern "C" void fn_00c9151c(Mx_00cf3dc4& p);
VR_00cf3dc4::~VR_00cf3dc4() { for (It_00cf3dc4* i = m_20.b(); m_20.ok(i); i = m_20.nx(i)) fn_00c9151c(*m_20.v(i)); m_20.cl(); }
// as ._ZN11VR_00cf3dc4D0Ev 00cf3dc4
