#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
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
struct M3 { float e[12]; float& o(int r, int c) { return e[c * 4 + r]; } float* cl(int i) { return &e[i * 4]; } void zr(int r) { float* t = &e[r]; for (int j = 0; j < 3; j++) t[j * 4] = 0.0f; } void z1(int r) { e[r] = 0.0f; e[r + 4] = 0.0f; e[r + 8] = 0.0f; } }; struct Ja { u8 z[96]; M3 m_96, m_144; }; static inline void on(Ja* p, int i) { p->m_96.z1(i); p->m_144.z1(i); p->m_144.o(i, i) = 1.0f; } static inline void z2(Ja* q, int i) { q->m_96.zr(i); q->m_144.zr(i); } static inline int tk(const u8& k, int i) { return (k >> (i * 2)) & 3; }
void f(const u8& k, char b, Ja* p, Ja* q) { if (k == 0) return; if (__builtin_expect(b == 0, 1)) { for (int i = 0; i < 3; i++) { if (__builtin_expect((k >> (2 * i)) & 3, 0)) on(p, i); } } else { for (int i = 0; i < 3; i++) { if (((k >> (2 * i)) & 3) == 0) continue; p->m_96.zr(i); p->m_144.zr(i); p->m_144.o(i, i) = 1.0f; q->m_96.zr(i); q->m_144.zr(i); } } }
// as ._Z1fRKhcP2JaS2_ 00feb578