// flags: -O3 -fno-strict-aliasing -fno-exceptions
// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e512d0 { char m_bool; hkBool_00e512d0() {} hkBool_00e512d0(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e512d0 { int m_finishing; };
struct hkThreadMemory_00e512d0 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e512d0* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e512d0 {  virtual ~hkBaseObject_00e512d0() ; virtual void __first_virtual(); };
struct hkReferencedObject_00e512d0 : hkBaseObject_00e512d0 {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00e512d0() : m_referenceCount(1) {} 
    hkReferencedObject_00e512d0(hkFinishLoadedObjectFlag_00e512d0) {}
    virtual ~hkReferencedObject_00e512d0() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e512d0* b = static_cast<hkReferencedObject_00e512d0*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e512d0* b = static_cast<hkReferencedObject_00e512d0*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e512d0> struct hkArray_00e512d0 { T_00e512d0* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e512d0() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e512d0(hkFinishLoadedObjectFlag_00e512d0) {}
  ~hkArray_00e512d0() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e512d0), 24); }
  T_00e512d0& operator[](int i) { return m_data[i]; } const T_00e512d0& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e512d0* begin() { return m_data; }
  void pushBack(const T_00e512d0& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e512d0)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Wd_00e512d0; struct En_00e512d0 { u32 a, b; Wd_00e512d0* w; u8 z[504]; u16 m_516; void fc(const struct Ev_00e512d0& e) __asm__("fn_00dfca48"); }; struct Wd_00e512d0; struct Ev_00e512d0 { u16 m_0; const void* m_4; En_00e512d0* m_8; En_00e512d0* m_12; u32 m_16; void* m_20; void* m_24; Ev_00e512d0(u16 id, const void* p, En_00e512d0* a, En_00e512d0* b, void* m, void* r) : m_0(id), m_4(p), m_8(a), m_12(b), m_20(m), m_24(r) {} }; extern "C" void fn_00e3a318(Wd_00e512d0* w, const Ev_00e512d0& e); static inline void fi(En_00e512d0* a, const Ev_00e512d0& e) { if (a->m_516) a->fc(e); }
static inline Wd_00e512d0* gw(En_00e512d0* a) { return a->w; } static inline void fi2(En_00e512d0& a, const Ev_00e512d0& e) { if (a.m_516) a.fc(e); }
static inline void fi3(En_00e512d0* a, const Ev_00e512d0& e) { unsigned long long h = (u32)a; if (((En_00e512d0*)(u32)h)->m_516) ((En_00e512d0*)(u32)h)->fc(e); }
struct CM_00e512d0 { u32 z[4]; union { En_00e512d0* m_16; u32 m_16u; }; En_00e512d0* m_20; void r(void* q, void* p); };
void CM_00e512d0::r(void* q, void* p) { En_00e512d0* a = m_16; En_00e512d0* b = m_20; Ev_00e512d0 e(0xffff, p, a, b, this, q); fn_00e3a318(a->w, e); fi(a, e); fi(b, e); }
