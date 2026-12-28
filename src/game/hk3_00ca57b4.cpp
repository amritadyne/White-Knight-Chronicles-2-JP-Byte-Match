// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00ca57b4_00ca57b4 { char m_bool; hkBool_00ca57b4_00ca57b4() {} hkBool_00ca57b4_00ca57b4(bool b) { m_bool = b; } void operator=(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00ca57b4_00ca57b4 { int m_finishing; };
struct hkThreadMemory_00ca57b4_00ca57b4 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00ca57b4_00ca57b4* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00ca57b4_00ca57b4 { hkBaseObject_00ca57b4_00ca57b4() {} virtual ~hkBaseObject_00ca57b4_00ca57b4() {} virtual void __first_virtual(); };
struct hkReferencedObject_00ca57b4_00ca57b4 : hkBaseObject_00ca57b4_00ca57b4 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00ca57b4_00ca57b4() : m_referenceCount(1) {} hkReferencedObject_00ca57b4_00ca57b4(const hkReferencedObject_00ca57b4_00ca57b4&) { m_referenceCount = 1; }
    hkReferencedObject_00ca57b4_00ca57b4(hkFinishLoadedObjectFlag_00ca57b4_00ca57b4) {}
    virtual ~hkReferencedObject_00ca57b4_00ca57b4() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00ca57b4_00ca57b4* b = static_cast<hkReferencedObject_00ca57b4_00ca57b4*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00ca57b4_00ca57b4* b = static_cast<hkReferencedObject_00ca57b4_00ca57b4*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 22); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00ca57b4_00ca57b4> struct hkArray_00ca57b4_00ca57b4 { T_00ca57b4_00ca57b4* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00ca57b4_00ca57b4() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00ca57b4_00ca57b4(hkFinishLoadedObjectFlag_00ca57b4_00ca57b4) {}
  ~hkArray_00ca57b4_00ca57b4() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00ca57b4_00ca57b4), 24); }
  T_00ca57b4_00ca57b4& operator[](int i) { return m_data[i]; } const T_00ca57b4_00ca57b4& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00ca57b4_00ca57b4* begin() { return m_data; }
  void pushBack(const T_00ca57b4_00ca57b4& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ca57b4_00ca57b4)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Skt_00ca57b4_00ca57b4; struct SRd_00ca57b4_00ca57b4 : hkReferencedObject_00ca57b4_00ca57b4 { virtual ~SRd_00ca57b4_00ca57b4() {} virtual void sr(); }; struct RA_00ca57b4_00ca57b4 : SRd_00ca57b4_00ca57b4 { Skt_00ca57b4_00ca57b4* m_s; RA_00ca57b4_00ca57b4() : m_s(0) {} virtual ~RA_00ca57b4_00ca57b4() {} virtual void k(); };
struct SWr_00ca57b4_00ca57b4 : hkReferencedObject_00ca57b4_00ca57b4 { virtual ~SWr_00ca57b4_00ca57b4() {} virtual void sw(); }; struct WA_00ca57b4_00ca57b4 : SWr_00ca57b4_00ca57b4 { Skt_00ca57b4_00ca57b4* m_s; WA_00ca57b4_00ca57b4(Skt_00ca57b4_00ca57b4* s = 0) : m_s(s) {} virtual ~WA_00ca57b4_00ca57b4() {} virtual void k(); };
struct Skt_00ca57b4_00ca57b4 : hkReferencedObject_00ca57b4_00ca57b4 { RA_00ca57b4_00ca57b4 m_r; WA_00ca57b4_00ca57b4 m_w; Skt_00ca57b4_00ca57b4(); virtual ~Skt_00ca57b4_00ca57b4() {} virtual void s(); static hkBool_00ca57b4_00ca57b4 s_ok; static void (*s_fn)(); };
struct PS3_00ca57b4_00ca57b4 : Skt_00ca57b4_00ca57b4 { int m_h; virtual ~PS3_00ca57b4_00ca57b4(); virtual void p(); };
extern "C" int fn_010584a8(int);
PS3_00ca57b4_00ca57b4::~PS3_00ca57b4_00ca57b4() { if (m_h != -1) { fn_010584a8(m_h); m_h = -1; } }
// as ._ZN21PS3_00ca57b4_00ca57b4D0Ev 00ca57b4
