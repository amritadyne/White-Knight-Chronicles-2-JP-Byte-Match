// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() { }  hkBaseObject(int) {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } 
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject* b = static_cast<hkReferencedObject*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T> struct hkArray { T* m_data; int m_size; int m_capacityAndFlags;
  hkArray() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray(hkFinishLoadedObjectFlag) {}
  ~hkArray() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), 24); }
  T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T* begin() { return m_data; }
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
static inline int bo(const void* b, const void* p) { return int(long(p)) - int(long(b)); }
struct BP { u32 m_id; s8 m_t, m_o; s8 m_q; void so(const void* p) { m_o = (s8)bo(this, p); } }; 
struct TB : BP { u32 m_cf; TB(int t) { m_q = -1; m_o = 127; m_t = t; m_id = 0; m_cf = 0; } }; struct Pr { void* a; int n; int c; Pr() : a(0), n(0), c(0x80000000) {} };
struct CB { const void* m_s; u32 m_k; const void* m_m; const CB* m_p; CB(const void* s, const void* m) { m_s = s; m_m = m; m_p = 0; m_k = 0xffffffff; } };
struct Bv { u32 z[4]; void* a; u32 y[6]; Bv() __asm__("fn_01056ce4"); };
struct Co : CB { s8 m_off; u8 m_fl; u16 m_18; TB m_b; Bv m_bv; float m_ap; Co(const void* s, const void* m, int t) : CB(s, m), m_off(0), m_b(t) { m_ap = -1.0f; m_b.so(this); m_fl = 0; m_18 = 0; } void own(const void* p) { m_off = (s8)bo(this, p); } };
struct LC : Co { hkArray<int> m_cl; LC(const void* s, const void* m, int t) : Co(s, m, t) {} };
struct Mt { u32 m_i; u16 m_c; Mt() { m_i = (u32)-47; m_c = 0; } }; struct Nm { const char* p; Nm() : p(0) {} };
struct WO : hkReferencedObject { void* m_8; u32 m_12; LC m_c; Mt m_mt; void* m_116; hkArray<int> m_120; void* m_132; WO(const hkReferencedObject* s, int t); virtual void w0(); };
WO::WO(const hkReferencedObject* s, int t) : m_8(0), m_12(0), m_c(s, 0, t), m_116(0) { m_c.own(this); if (s) s->addReference(); m_132 = 0; }
// as ._ZN2WOC1EPK18hkReferencedObjecti 00e1feac
// as ._ZN2WOC2EPK18hkReferencedObjecti 00e20118
