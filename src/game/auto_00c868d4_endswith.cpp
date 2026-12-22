#include "wkc2.h"

extern "C" {

struct hkBool { char m_bool; hkBool(bool b) { m_bool = b; } };
struct hkString {
    char* m_data; int m_size; int m_cap;
    int getLength() const { return m_size - 1; }
    const char* cString() const { return m_data; }
};
hkBool fn_00c87408(const hkString* a1, const hkString* a2) {
    if (a1->getLength() < a2->getLength()) return false;
    int start = a1->getLength() - a2->getLength();
    for (int i = 0; i < a2->getLength(); i++) {
        if (a1->m_data[start + i] != a2->m_data[i]) return false;
    }
    return true;
}

}
