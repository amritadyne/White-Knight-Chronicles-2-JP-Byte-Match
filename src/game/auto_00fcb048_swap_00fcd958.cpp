#include "wkc2.h"

template <typename T> inline void hkswap(T& a, T& b) { T t = a; a = b; b = t; }
extern "C" {

struct hkBool { char m_bool; hkBool(bool b) { m_bool = b; } };
struct arr { void* m_data; int m_size; int m_cap; };
void fn_00fcd958(arr* a0, arr* a1) {
    void* d = a0->m_data; int s = a0->m_size; int c = a0->m_cap;
    a0->m_data = a1->m_data; a0->m_size = a1->m_size; a0->m_cap = a1->m_cap;
    a1->m_data = d; a1->m_size = s; a1->m_cap = c;
}

}
