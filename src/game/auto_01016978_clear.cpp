#include "wkc2.h"

extern "C" {

struct ent { u8 a; u8 b; u16 c; };
struct tbl { ent e[8]; u8 f_20; u8 m_count; u8 m_dirty; };
void fn_01021140(tbl* t) {
    ent* e = t->e;
    for (int i = 0; i < 8; i++, e++) e->c = 0;
    t->m_count = 0; t->f_20 = 0; t->m_dirty = 0;
}


void fn_010211e8(tbl* t) {
    ent* e = t->e;
    for (int i = 0; i < 8; i++, e++) e->c = 0;
    t->m_count = 0; t->f_20 = 0; t->m_dirty = 0;
}

}
