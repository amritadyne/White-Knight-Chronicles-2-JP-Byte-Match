// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d800ac { char m_bool; hkBool_00d800ac() {} hkBool_00d800ac(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d800ac { int m_finishing; };
struct hkThreadMemory_00d800ac { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d800ac* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d800ac { hkBaseObject_00d800ac() {} virtual ~hkBaseObject_00d800ac() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d800ac : hkBaseObject_00d800ac {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00d800ac() : m_referenceCount(1) {} 
    hkReferencedObject_00d800ac(hkFinishLoadedObjectFlag_00d800ac) {}
    virtual ~hkReferencedObject_00d800ac() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d800ac* b = static_cast<hkReferencedObject_00d800ac*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d800ac* b = static_cast<hkReferencedObject_00d800ac*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d800ac> struct hkArray_00d800ac { T_00d800ac* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d800ac() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d800ac(hkFinishLoadedObjectFlag_00d800ac) {}
  ~hkArray_00d800ac() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d800ac), 24); }
  T_00d800ac& operator[](int i) { return m_data[i]; } const T_00d800ac& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d800ac* begin() { return m_data; }
  void pushBack(const T_00d800ac& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d800ac)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00d800ac { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct CP_00d800ac { hkV_00d800ac p; hkV_00d800ac n; void operator=(const CP_00d800ac& o) { V4 b = o.p.q; V4 a = o.n.q; p.q = b; n.q = a; } }; struct Pt_00d800ac { CP_00d800ac m_c; }; struct CC_00d800ac { void* v; float m_4; hkBool_00d800ac m_8; CP_00d800ac m_16; void a(const Pt_00d800ac& p); };
void CC_00d800ac::a(const Pt_00d800ac& p) { CP_00d800ac& s = m_16; hkBool_00d800ac& hb = m_8; if (!hb || p.m_c.n(3) < m_16.n(3)) { hb = true; const CP_00d800ac& d = p.m_c; s = d; m_4 = d.n(3); } }
// as ._ZN11CC_00d800ac1aERK11Pt_00d800ac 00d800ac
