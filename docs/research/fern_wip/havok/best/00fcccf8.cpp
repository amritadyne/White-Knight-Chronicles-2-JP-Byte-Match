#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } 
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() { m_referenceCount = 0; }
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
struct Tm { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void* al(int n); virtual void fr(void* p); int z[3]; char* m_16; int y; char* m_24; char* m_28; void dc(void* p, int n, int k) __asm__("fn_00c8f930"); char* gt(int n) { void* r; char* c = m_16; char* e = c + n; if ((u32)e > (u32)m_28) { r = al(n); } else { r = c; m_16 = e; } return (char*)r; } void rl(void* p) { m_16 = (char*)p; if ((int)m_24 == (int)p) fr(m_24); } }; extern __thread Tm* tls_m __asm__("hkThreadMemory__s_threadMemoryInstance"); extern "C" void fn_010571c4(void*, int, int); template <class T> struct Hk { T* d; int n; int cap; T& operator[](int i) const { return d[i]; } void rs(int k) { const int o = cap & 0x3fffffff; if (k > o) { const int c2 = 2 * o; fn_010571c4(this, k < c2 ? c2 : k, sizeof(T)); } } }; template <class T> struct Lb { T* p; int n; Lb(int k) : p(0) { p = (T*)tls_m->gt((k * sizeof(T) + 16) & ~15); } T& operator[](int i) { return p[i]; } ~Lb() { tls_m->rl(p); } }; struct Sp { const Hk<int>* m_0; int m_4; void tr(const Hk<int>& a, Hk<int>& o) const; };
void Sp::tr(const Hk<int>& a, Hk<int>& o) const { { const int n = m_4; o.rs(n); o.n = n; } const int n = a.n; if (n > 0) { Lb<int> s(n); int t = 0; for (int i = 0; i < n; i++) { s[i] = t; t += a[i]; } const int* c = m_0->d; int* q = o.d; for (int j = 0; j < m_4; j++) { int& r = s[c[j]]; const int k = r; r = k + 1; q[k] = j; } } }
// as ._ZNK2Sp2trERK2HkIiERS1_ 00fcccf8