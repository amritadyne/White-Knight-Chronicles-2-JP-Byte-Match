// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cf90f8 { char m_bool; hkBool_00cf90f8() {} hkBool_00cf90f8(bool b) { m_bool = b; }  operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cf90f8 { int m_finishing; };
struct hkThreadMemory_00cf90f8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cf90f8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cf90f8 { hkBaseObject_00cf90f8() { }  hkBaseObject_00cf90f8(int) {} virtual ~hkBaseObject_00cf90f8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cf90f8 : hkBaseObject_00cf90f8 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00cf90f8() : m_referenceCount(1) {} 
    hkReferencedObject_00cf90f8(hkFinishLoadedObjectFlag_00cf90f8) {}
    virtual ~hkReferencedObject_00cf90f8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cf90f8* b = static_cast<hkReferencedObject_00cf90f8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cf90f8* b = static_cast<hkReferencedObject_00cf90f8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cf90f8> struct hkArray_00cf90f8 { T_00cf90f8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cf90f8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cf90f8(hkFinishLoadedObjectFlag_00cf90f8) {}
  ~hkArray_00cf90f8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cf90f8), 24); }
  T_00cf90f8& operator[](int i) { return m_data[i]; } const T_00cf90f8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cf90f8* begin() { return m_data; }
  void pushBack(const T_00cf90f8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cf90f8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
static inline void* al(int n, int c) { return TM->allocateChunk(n, c); } static inline char* al2(int n) { return (char*)TM->allocateChunk(n * sizeof(char), 24); } struct Str_00cf90f8 { char* s; int n; int c; Str_00cf90f8() { s = (char*)TM->allocateChunk(1, 24); n = 1; c = 1; s[0] = 0; } }; struct PP_00cf90f8 { const Str_00cf90f8* p; }; static inline PP_00cf90f8 pp(const Str_00cf90f8& s) { PP_00cf90f8 p = {&s}; return p; } struct SM_00cf90f8 { int m[3]; void ct(PP_00cf90f8 s) __asm__("fn_01056a94"); SM_00cf90f8(const Str_00cf90f8& s) { PP_00cf90f8 p; p.p = &s; ct(p); } };
struct Cl_00cf90f8 { const void* find(const char*) const __asm__("fn_00c93828"); }; extern const Cl_00cf90f8 g_c;
struct TR_00cf90f8 { const void* m_0; void* m_4; Str_00cf90f8 m_8; Str_00cf90f8 m_20; void* m_32; void* m_36; SM_00cf90f8 m_40; TR_00cf90f8(void* a, void* b, void* c); };
TR_00cf90f8::TR_00cf90f8(void* a, void* b, void* c) : m_4(a), m_32(b), m_36(c), m_40(m_20) { m_0 = g_c.find("Type"); }
// as ._ZN11TR_00cf90f8C1EPvS0_S0_ 00cf90f8
// as ._ZN11TR_00cf90f8C2EPvS0_S0_ 00cf91f8
