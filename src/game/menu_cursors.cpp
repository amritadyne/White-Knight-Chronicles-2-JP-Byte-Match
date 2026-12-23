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

int fn_006de420(int a0, item_menu* menu, menu_event* e, int a3, u8 on) {
    if (e) {
        menu_cursor* cursor = fn_00073a50();
        if (cursor) {
            if (e->item != 798) return 0;
            if (on == 0) {
                cursor->shown = on;
                return 1;
            }
            u32 v = menu->f_194;
            int w = fn_0004dd20(menu, v, 796, 1);
            int h = fn_0004dccc(menu, v, 796, 1) - 12;
            item_point p;
            fn_0004e14c(menu, v, 796, 0, &p.x, &p.y);
            cursor->shown = true;
            fn_0008a70c(cursor, (short)p.x, (short)(p.y + 12), (short)(w + p.x), (short)(h + p.y));
            return 1;
        }
    }
    return 0;
}

int fn_006e095c(int a0, item_menu* menu, menu_event* e, int a3, u8 on) {
    if (e) {
        menu_cursor* cursor = fn_00073a50();
        if (cursor) {
            if (e->item != 1675) return 0;
            if (on == 0) {
                cursor->shown = on;
                return 1;
            }
            u32 v = menu->f_194;
            int w = fn_0004dd20(menu, v, 1673, 1);
            int h = fn_0004dccc(menu, v, 1673, 1) - 12;
            item_point p;
            fn_0004e14c(menu, v, 1673, 0, &p.x, &p.y);
            cursor->shown = true;
            fn_0008a70c(cursor, (short)p.x, (short)(p.y + 12), (short)(w + p.x), (short)(h + p.y));
            return 1;
        }
    }
    return 0;
}

int fn_006ee640(int a0, item_menu* menu, menu_event* e, int a3, u8 on) {
    if (e) {
        menu_cursor* cursor = fn_00073a50();
        if (cursor) {
            if (e->item != 605) return 0;
            if (on == 0) {
                cursor->shown = on;
                return 1;
            }
            u32 v = menu->f_194;
            int w = fn_0004dd20(menu, v, 621, 1);
            int h = fn_0004dccc(menu, v, 621, 1) - 12;
            item_point p;
            fn_0004e14c(menu, v, 621, 0, &p.x, &p.y);
            cursor->shown = true;
            fn_0008a70c(cursor, (short)p.x, (short)(p.y + 12), (short)(w + p.x), (short)(h + p.y));
            return 1;
        }
    }
    return 0;
}

int fn_00703adc(int a0, item_menu* menu, menu_event* e, int a3, u8 on) {
    if (e) {
        menu_cursor* cursor = fn_00073a50();
        if (cursor) {
            if (e->item != 718) return 0;
            if (on == 0) {
                cursor->shown = on;
                return 1;
            }
            u32 v = menu->f_194;
            int w = fn_0004dd20(menu, v, 715, 1);
            int h = fn_0004dccc(menu, v, 715, 1) - 12;
            item_point p;
            fn_0004e14c(menu, v, 715, 0, &p.x, &p.y);
            cursor->shown = true;
            fn_0008a70c(cursor, (short)p.x, (short)(p.y + 12), (short)(w + p.x), (short)(h + p.y));
            return 1;
        }
    }
    return 0;
}

int fn_00719a2c(int a0, item_menu* menu, menu_event* e, int a3, u8 on) {
    if (e) {
        menu_cursor* cursor = fn_00073a50();
        if (cursor) {
            if (e->item != 1094) return 0;
            if (on == 0) {
                cursor->shown = on;
                return 1;
            }
            u32 v = menu->f_194;
            int w = fn_0004dd20(menu, v, 1092, 1);
            int h = fn_0004dccc(menu, v, 1092, 1) - 12;
            item_point p;
            fn_0004e14c(menu, v, 1092, 0, &p.x, &p.y);
            cursor->shown = true;
            fn_0008a70c(cursor, (short)p.x, (short)(p.y + 12), (short)(w + p.x), (short)(h + p.y));
            return 1;
        }
    }
    return 0;
}

int fn_007459ec(int a0, item_menu* menu, menu_event* e, int a3, u8 on) {
    if (e) {
        menu_cursor* cursor = fn_00073a50();
        if (cursor) {
            if (e->item != 913) return 0;
            if (on == 0) {
                cursor->shown = on;
                return 1;
            }
            u32 v = menu->f_194;
            int w = fn_0004dd20(menu, v, 909, 1);
            int h = fn_0004dccc(menu, v, 909, 1) - 12;
            item_point p;
            fn_0004e14c(menu, v, 909, 0, &p.x, &p.y);
            cursor->shown = true;
            fn_0008a70c(cursor, (short)p.x, (short)(p.y + 12), (short)(w + p.x), (short)(h + p.y));
            return 1;
        }
    }
    return 0;
}

int fn_00756bd4(int a0, item_menu* menu, menu_event* e, int a3, u8 on) {
    if (e) {
        menu_cursor* cursor = fn_00073a50();
        if (cursor) {
            if (e->item != 1479) return 0;
            if (on == 0) {
                cursor->shown = on;
                return 1;
            }
            u32 v = menu->f_194;
            int w = fn_0004dd20(menu, v, 1476, 1);
            int h = fn_0004dccc(menu, v, 1476, 1) - 12;
            item_point p;
            fn_0004e14c(menu, v, 1476, 0, &p.x, &p.y);
            cursor->shown = true;
            fn_0008a70c(cursor, (short)p.x, (short)(p.y + 12), (short)(w + p.x), (short)(h + p.y));
            return 1;
        }
    }
    return 0;
}

int fn_0078ab68(int a0, item_menu* menu, menu_event* e, int a3, u8 on) {
    if (e) {
        menu_cursor* cursor = fn_00073a50();
        if (cursor) {
            if (e->item != 1929) return 0;
            if (on == 0) {
                cursor->shown = on;
                return 1;
            }
            u32 v = menu->f_194;
            int w = fn_0004dd20(menu, v, 1925, 1);
            int h = fn_0004dccc(menu, v, 1925, 1) - 12;
            item_point p;
            fn_0004e14c(menu, v, 1925, 0, &p.x, &p.y);
            cursor->shown = true;
            fn_0008a70c(cursor, (short)p.x, (short)(p.y + 12), (short)(w + p.x), (short)(h + p.y));
            return 1;
        }
    }
    return 0;
}

int fn_007aadc8(int a0, item_menu* menu, menu_event* e, int a3, u8 on) {
    if (e) {
        menu_cursor* cursor = fn_00073a50();
        if (cursor) {
            if (e->item != 1929) return 0;
            if (on == 0) {
                cursor->shown = on;
                return 1;
            }
            u32 v = menu->f_194;
            int w = fn_0004dd20(menu, v, 1925, 1);
            int h = fn_0004dccc(menu, v, 1925, 1) - 12;
            item_point p;
            fn_0004e14c(menu, v, 1925, 0, &p.x, &p.y);
            cursor->shown = true;
            fn_0008a70c(cursor, (short)p.x, (short)(p.y + 12), (short)(w + p.x), (short)(h + p.y));
            return 1;
        }
    }
    return 0;
}

}
