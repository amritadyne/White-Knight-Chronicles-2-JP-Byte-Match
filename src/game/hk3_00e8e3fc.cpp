// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e8e3fc { char m_bool; hkBool_00e8e3fc() {} hkBool_00e8e3fc(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e8e3fc { int m_finishing; };
struct hkThreadMemory_00e8e3fc { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e8e3fc* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e8e3fc { hkBaseObject_00e8e3fc() {} virtual ~hkBaseObject_00e8e3fc() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e8e3fc : hkBaseObject_00e8e3fc {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e8e3fc() : m_referenceCount(1) {} 
    hkReferencedObject_00e8e3fc(hkFinishLoadedObjectFlag_00e8e3fc) {}
    virtual ~hkReferencedObject_00e8e3fc() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e8e3fc* b = static_cast<hkReferencedObject_00e8e3fc*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e8e3fc* b = static_cast<hkReferencedObject_00e8e3fc*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e8e3fc> struct hkArray_00e8e3fc { T_00e8e3fc* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e8e3fc() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e8e3fc(hkFinishLoadedObjectFlag_00e8e3fc) {}
  ~hkArray_00e8e3fc() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e8e3fc), 24); }
  T_00e8e3fc& operator[](int i) { return m_data[i]; } const T_00e8e3fc& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e8e3fc* begin() { return m_data; }
  void pushBack(const T_00e8e3fc& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e8e3fc)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Nd_00e8e3fc { u32 z[3]; u32 m_12; }; struct Op_00e8e3fc { u32 z[3]; u32 m_12; }; struct Pq_00e8e3fc { u32 a, b; }; struct Ov_00e8e3fc { Pq_00e8e3fc* d; int n; int c; Pq_00e8e3fc& ex() { if (n == (c & 0x3fffffff)) fn_00c86620(this, 8); Pq_00e8e3fc& r = d[n]; n++; return r; } }; struct Ua_00e8e3fc { u16* d; int n; int c; int ix(u16 k) const { for (int i = 0; i < n; i++) if (d[i] == k) return i; return -1; } void rm(int i) { n--; u16* e = d; e[i] = e[n]; } }; struct An_00e8e3fc { u32 y; Ua_00e8e3fc m_4; }; struct AS_00e8e3fc { void r(Nd_00e8e3fc& a, int k, Op_00e8e3fc& b, Ov_00e8e3fc& o); };
void AS_00e8e3fc::r(Nd_00e8e3fc& a, int k, Op_00e8e3fc& b, Ov_00e8e3fc& o) { if ((b.m_12 & 1) == 0) { Pq_00e8e3fc& p = o.ex(); p.a = a.m_12; p.b = b.m_12; } else { char* z = (char*)this; z += b.m_12 & ~1; An_00e8e3fc& n = *(An_00e8e3fc*)z; n.m_4.rm(n.m_4.ix(k)); } }
// as ._ZN11AS_00e8e3fc1rER11Nd_00e8e3fciR11Op_00e8e3fcR11Ov_00e8e3fc 00e8e3fc
