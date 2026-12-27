// Moves a menu's cursor to one of its items, or hides it.
#include "wkc2.h"

struct item_point {
    u16 x;
    u16 y;
};

struct item_menu {
    char pad_0[404];
    u32 f_194;
};

struct menu_event {
    char pad_0[48];
    u32 item;
};

struct menu_cursor {
    char pad_0[460];
    bool shown;
};

extern "C" {

menu_cursor* fn_00073a50(void);
int fn_0004dd20(void*, u32, int, int);
int fn_0004dccc(void*, u32, int, int);
void fn_0004e14c(void*, u32, int, int, void*, void*);
void fn_0008a70c(void*, int, int, int, int);

int fn_006fd5e4(int a0, item_menu* menu, menu_event* e, int a3, u8 on) {
    if (e) {
        menu_cursor* cursor = fn_00073a50();
        if (cursor) {
            if (e->item != 76) return 0;
            if (on == 0) {
                cursor->shown = on;
                return 1;
            }
            u32 v = menu->f_194;
            int w = fn_0004dd20(menu, v, 71, 1);
            int h = fn_0004dccc(menu, v, 71, 1) - 12;
            item_point p;
            fn_0004e14c(menu, v, 71, 0, &p.x, &p.y);
            cursor->shown = true;
            fn_0008a70c(cursor, (short)p.x, (short)p.y, (short)(w + p.x), (short)(h + p.y));
            return 1;
        }
    }
    return 0;
}

















}
