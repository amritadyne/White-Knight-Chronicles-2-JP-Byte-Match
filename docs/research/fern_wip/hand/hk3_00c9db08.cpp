// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00c9db08 { char m_bool; hkBool_00c9db08() {} hkBool_00c9db08(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00c9db08 { int m_finishing; };
struct hkThreadMemory_00c9db08 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00c9db08* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00c9db08 {  virtual ~hkBaseObject_00c9db08() {} virtual void __first_virtual(); };
struct hkReferencedObject_00c9db08 : hkBaseObject_00c9db08 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00c9db08() { m_referenceCount = 1; } 
    hkReferencedObject_00c9db08(hkFinishLoadedObjectFlag_00c9db08) {}
    virtual ~hkReferencedObject_00c9db08() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00c9db08* b = static_cast<hkReferencedObject_00c9db08*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00c9db08* b = static_cast<hkReferencedObject_00c9db08*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00c9db08> struct hkArray_00c9db08 { T_00c9db08* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00c9db08() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00c9db08(hkFinishLoadedObjectFlag_00c9db08) {}
  ~hkArray_00c9db08() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00c9db08), 24); }
  T_00c9db08& operator[](int i) { return m_data[i]; } const T_00c9db08& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00c9db08* begin() { return m_data; }
  void pushBack(const T_00c9db08& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00c9db08)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct St_00c9db08 { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual int rd(void* b, int n); virtual int sk(int n); virtual void a7(); virtual int mk(int n); virtual int rw(); }; extern "C" int fn_00ca330c(St_00c9db08*); static inline void ws(St_00c9db08* s) { char b[64]; int n; while (true) { s->mk(64); n = s->rd(b, 64); if (n == 0) return; for (int i = 0; i < n; i++) { const char c = b[i]; if (c != 32 && c != 9 && c != 13 && c != 10) { s->rw(); s->sk(i); return; } } } } struct Ta_00c9db08 { u32 z[2]; St_00c9db08* m_8; int rl(char* b, int n, char e); };
int Ta_00c9db08::rl(char* b, int n, char e) { ws(m_8); for (int i = 0; i < n; i++) { int c = fn_00ca330c(m_8); if (c == -1 || c == e) { b[i] = 0; return i; } b[i] = c; } return -1; }
// as ._ZN11Ta_00c9db082rlEPcic 00c9db08
