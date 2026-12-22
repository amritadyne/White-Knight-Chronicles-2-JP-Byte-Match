#include "wkc2.h"

extern "C" {

enum hkResult { HK_SUCCESS = 0, HK_FAILURE = 1 };
struct item { int value; const char* name; };
struct hkClassEnum { const char* m_name; const item* m_items; int m_numItems; };
hkResult fn_00c94654(const hkClassEnum* a0, int a1, const char** a2) {
    for (int i = 0; i < a0->m_numItems; i++) {
        if (a0->m_items[i].value == a1) {
            *a2 = a0->m_items[i].name;
            return HK_SUCCESS;
        }
    }
    return HK_FAILURE;
}

}
