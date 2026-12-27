// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e1feac { char m_bool; hkBool_00e1feac() {} hkBool_00e1feac(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e1feac { int m_finishing; };
struct hkThreadMemory_00e1feac { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e1feac* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e1feac { hkBaseObject_00e1feac() { }  hkBaseObject_00e1feac(int) {} virtual ~hkBaseObject_00e1feac() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e1feac : hkBaseObject_00e1feac {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00e1feac() { m_referenceCount = 1; } 
    hkReferencedObject_00e1feac(hkFinishLoadedObjectFlag_00e1feac) {}
    virtual ~hkReferencedObject_00e1feac() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e1feac* b = static_cast<hkReferencedObject_00e1feac*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e1feac* b = static_cast<hkReferencedObject_00e1feac*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e1feac> struct hkArray_00e1feac { T_00e1feac* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e1feac() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e1feac(hkFinishLoadedObjectFlag_00e1feac) {}
  ~hkArray_00e1feac() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e1feac), 24); }
  T_00e1feac& operator[](int i) { return m_data[i]; } const T_00e1feac& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e1feac* begin() { return m_data; }
  void pushBack(const T_00e1feac& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e1feac)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
static inline int bo(const void* b, const void* p) { return int(long(p)) - int(long(b)); }
struct BP_00e1feac { u32 m_id; s8 m_t, m_o; s8 m_q; void so(const void* p) { m_o = (s8)bo(this, p); } }; 
struct TB_00e1feac : BP_00e1feac { u32 m_cf; TB_00e1feac(int t) { m_q = -1; m_o = 127; m_t = t; m_id = 0; m_cf = 0; } }; struct Pr_00e1feac { void* a; int n; int c; Pr_00e1feac() : a(0), n(0), c(0x80000000) {} };
struct CB_00e1feac { const void* m_s; u32 m_k; const void* m_m; const CB_00e1feac* m_p; CB_00e1feac(const void* s, const void* m) { m_s = s; m_m = m; m_p = 0; m_k = 0xffffffff; } };
struct Bv_00e1feac { u32 z[4]; void* a; u32 y[6]; Bv_00e1feac() __asm__("fn_01056ce4"); };
struct Co_00e1feac : CB_00e1feac { s8 m_off; u8 m_fl; u16 m_18; TB_00e1feac m_b; Bv_00e1feac m_bv; float m_ap; Co_00e1feac(const void* s, const void* m, int t) : CB_00e1feac(s, m), m_off(0), m_b(t) { m_ap = -1.0f; m_b.so(this); m_fl = 0; m_18 = 0; } void own(const void* p) { m_off = (s8)bo(this, p); } };
struct LC_00e1feac : Co_00e1feac { hkArray_00e1feac<int> m_cl; LC_00e1feac(const void* s, const void* m, int t) : Co_00e1feac(s, m, t) {} };
struct Mt_00e1feac { u32 m_i; u16 m_c; Mt_00e1feac() { m_i = (u32)-47; m_c = 0; } }; struct Nm_00e1feac { const char* p; Nm_00e1feac() : p(0) {} };
struct WO_00e1feac : hkReferencedObject_00e1feac { void* m_8; u32 m_12; LC_00e1feac m_c; Mt_00e1feac m_mt; void* m_116; hkArray_00e1feac<int> m_120; void* m_132; WO_00e1feac(const hkReferencedObject_00e1feac* s, int t); virtual void w0(); };
WO_00e1feac::WO_00e1feac(const hkReferencedObject_00e1feac* s, int t) : m_8(0), m_12(0), m_c(s, 0, t), m_116(0) { m_c.own(this); if (s) s->addReference(); m_132 = 0; }
// as ._ZN11WO_00e1feacC1EPK27hkReferencedObject_00e1feaci 00e1feac
// as ._ZN11WO_00e1feacC2EPK27hkReferencedObject_00e1feaci 00e20118
