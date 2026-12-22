#include "wkc2.h"

extern "C" {

int fn_00c8701c(u32, u32);
struct hkBool { char m_bool; hkBool(bool b) { m_bool = b; } };
struct nm { u32 f_0; };
struct node { u32 name; node* next; };
hkBool fn_00c93230(nm* a1, node* a2) {
    for (node* n = a2; n; n = n->next) {
        if (fn_00c8701c(n->name, a1->f_0) == 0) {
            return true;
        }
    }
    return false;
}

}
