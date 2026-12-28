#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() { }  hkBaseObject(int) {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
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
struct Is { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual int rd(void* b, int n); virtual void a6(); virtual void a7(); virtual void mk(int n); virtual void rw(); }; extern "C" { void fn_00c86b30(void*, int, int); int fn_00c86adc(const char*); int fn_00c86ff0(const char*, const char*, int); } struct Hd { int m[10]; s8 m_40; u8 y[23]; Hd() { fn_00c86b30(this, -1, 64); m[0] = 0x57e0e057; m[1] = 0x10c0c010; m_40 = 0; } }; struct Ft { int v; Ft(int x) : v(x) {} }; static inline const char* fi(const char* p, const char* e) { for (; p != e; ++p) if (*p == 60) return p; return 0; } static inline int mn(int a, int b) { return a > b ? b : a; }
Ft f(Is* s) { s->mk(64); __attribute__((aligned(16))) char b[64]; if (s->rd(b, 64) == 64) { s->rw(); Hd h;  if (((int*)b)[0] == h.m[0] && ((int*)b)[1] == h.m[1]) return Ft(2); int i = 0; for (; i < 64; i++) if (b[i] == 60) break; if (i < 64) { const char* p = b + i; const char* e = b + 64; const char* ts[] = { "<?xml", "<hkpackfile", "<hksection", 0 }; const int r = e - p; for (int k = 0; ts[k] != 0; k++) { const int l = fn_00c86adc(ts[k]); if (fn_00c86ff0(p, ts[k], mn(r, l)) == 0) return Ft(3); } } return Ft(1); } return Ft(0); }
// as ._Z1fP2Is 00cda390