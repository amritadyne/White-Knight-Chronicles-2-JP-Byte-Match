#include "wkc2.h"

extern "C" {

struct hkBool { char m_bool; hkBool(bool b) { m_bool = b; } };
struct hkString {
    char* m_data; int m_size; int m_cap;
    int getLength() const { return m_size - 1; }
    const char* cString() const { return m_data; }
};
int fn_00c87108(const hkString* a0, char a1, int a2, int a3) {
    int end = a0->getLength();
    if (a3 < end) end = a3;
    for (int i = end - 1; i >= a2; i--) {
        if (a0->m_data[i] == a1) return i;
    }
    return -1;
}

}
