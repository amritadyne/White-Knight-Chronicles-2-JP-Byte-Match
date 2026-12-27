#include <altivec.h>
typedef vector float V4;
struct hkBool { volatile char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } 
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() {}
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
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_size++; m_data[m_size] = t; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Ap { u32 z; }; extern "C" int fn_00da39f8(u32 k, const Ap& a, int z, u16* o); struct Hf { u32 z[4]; int m_16, m_20; }; struct U2 { u16* d; int n; int c; void rr(int n, int s) __asm__("fn_00c86700"); void rv(int k) { const u32 o = c & 0x3fffffff; if (o < k) { rr(k, 2); } } void rs(int k) { const int o = c & 0x3fffffff; if (k > o) { int c2 = o; c2 *= 2; rr(k < c2 ? c2 : k, 2); } n = k; } }; struct TC { virtual ~TC(); virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual u32 fk() const; virtual u32 nk(u32 k) const; u32 z[4]; hkBool m_20; const Hf* m_24; u32 y[2]; U2 m_36; __attribute__((always_inline)) void fw_an(const Ap& a); };
inline void TC::fw_an(const Ap& a)  { const int n = (m_24->m_16 * 2 - 2) * (m_24->m_20 - 1); m_36.rv(n); m_36.rs(n); int i = 0; for (u32 k = fk(); k != 0xffffffff; k = nk(k)) { fn_00da39f8(k, a, 0, &m_36.d[2 * i++]); } m_20 = true; }
void f(u32 self, const Ap& a) { ((TC*)self)->fw_an(a); }
// as ._Z1fjRK2Ap 00de4008
