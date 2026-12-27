#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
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
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
extern float g_v[31][6] __asm__("lbl_0157b350"); extern "C" { float fn_010574e4(float); float fn_010574f4(float); } static inline float mn(float a, float b) { return (float)__fsel(b - a, a, b); } static inline float mx(float a, float b) { return (float)__fsel(a - b, a, b); }
void f(float a, float b) { for (int i = 0; i < 31; i++) { const float t = (float)i * 0.20943951f - 3.14159265f;  if (t < 0.0f) { g_v[i][0] = 1.0f; g_v[i][1] = 0.0f; const float u = 3.14159265f - __fabsf(t); const float w = u - a; if (b < w) g_v[i][2] = fn_010574e4(b); else g_v[i][2] = fn_010574e4(mx(w, 0.0f)); g_v[i][3] = fn_010574e4(mx(w, 0.0f)); g_v[i][4] = fn_010574e4(u); g_v[i][5] = fn_010574f4(u); } else { g_v[i][0] = fn_010574e4(t); g_v[i][1] = fn_010574f4(t); const float u = t + a; const float w = mn(3.14159265f, u); g_v[i][2] = fn_010574e4(w); const float k = 3.14159265f - b; if (u < k) g_v[i][3] = fn_010574e4(k); else g_v[i][3] = fn_010574e4(w); g_v[i][4] = -1.0f; g_v[i][5] = 0.0f; } } }
// as ._Z1fff 00fe5134