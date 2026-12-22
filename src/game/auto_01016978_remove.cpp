#include "wkc2.h"

extern "C" {

struct ent { u8 a; u8 b; u16 c; };
struct tbl { ent e[8]; u8 f_20; u8 m_count; u8 m_dirty; };
void fn_0102119c(tbl* t, int i) {
    int n = t->m_count - 1;
    t->m_count--;
    t->m_dirty = 0;
    t->e[i] = t->e[n];
}

}
