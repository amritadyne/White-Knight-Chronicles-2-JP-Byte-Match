// The dialogs of the network menu: each fills in a request (its text comes from
// the message table), hands it on by value and sets the menu's next state.
#include "wkc2.h"

extern "C" {

void* fn_00bc80a0(void* to, int byte, unsigned size);   // memset
char* fn_00bc87a0(char* to, const char* from);          // strcpy
void fn_00bc80c0(void* task, u32 arg);

}

struct dialog_request {
    u32 id;
    u16 kind;
    char text[512];
    char names[2][128];

    dialog_request() : id(0), kind(0) {
        fn_00bc80a0(text, 0, 512);
        fn_00bc80a0(names, 0, 256);
    }
};

enum menu_state { menu_idle, menu_last = 255 };

struct net_menu {
    char pad_0[10296];
    menu_state state;
};

// the menu, then the number of each message
struct menu_messages {
    net_menu* menu;
    u32 number[32];
};

struct menu_task {
    char pad_0[120];
    void* f_78;
};

struct menu_caller {
    u32 f_0;
    u32 f_4;
};

extern "C" {

const char* fn_008f5b1c(net_menu* m, u32 number);       // the text of a message
void fn_008f593c(net_menu* m, const char* text);
void fn_008f8be4(net_menu* m, int buttons, u32 owner, dialog_request r, int icon);

extern menu_messages g_009264d0_0;

void fn_009264d0(menu_caller* a0) {
    dialog_request r;
    r.id = 0;
    fn_00bc87a0(r.text, fn_008f5b1c(g_009264d0_0.menu, g_009264d0_0.number[4]));
    fn_008f8be4(g_009264d0_0.menu, 0, a0->f_4, r, 3);
    g_009264d0_0.menu->state = (menu_state)33;
}

extern menu_messages g_009265f4_0;

void fn_009265f4(menu_caller* a0) {
    dialog_request r;
    r.id = 0;
    fn_00bc87a0(r.text, fn_008f5b1c(g_009265f4_0.menu, g_009265f4_0.number[7]));
    fn_008f8be4(g_009265f4_0.menu, 17, a0->f_4, r, 0);
    g_009265f4_0.menu->state = (menu_state)6;
}

extern menu_messages g_009267c8_0;

void fn_009267c8(menu_caller* a0) {
    dialog_request r;
    r.id = 0;
    fn_00bc87a0(r.text, fn_008f5b1c(g_009267c8_0.menu, g_009267c8_0.number[26]));
    fn_008f8be4(g_009267c8_0.menu, 17, a0->f_4, r, 0);
    g_009267c8_0.menu->state = (menu_state)32;
}

extern menu_messages g_00926df4_0;

void fn_00926df4(menu_caller* a0) {
    dialog_request r;
    r.id = 0;
    fn_00bc87a0(r.text, fn_008f5b1c(g_00926df4_0.menu, g_00926df4_0.number[18]));
    fn_008f8be4(g_00926df4_0.menu, 17, a0->f_4, r, 0);
    g_00926df4_0.menu->state = (menu_state)18;
}

extern menu_messages g_00926f18_0;

void fn_00926f18(menu_caller* a0) {
    dialog_request r;
    r.id = 0;
    fn_00bc87a0(r.text, fn_008f5b1c(g_00926f18_0.menu, g_00926f18_0.number[24]));
    fn_008f8be4(g_00926f18_0.menu, 17, a0->f_4, r, 0);
    g_00926f18_0.menu->state = (menu_state)28;
}

extern menu_messages g_0092719c_0;

void fn_0092719c(menu_caller* a0) {
    dialog_request r;
    r.id = 0;
    fn_00bc87a0(r.text, fn_008f5b1c(g_0092719c_0.menu, g_0092719c_0.number[19]));
    fn_008f8be4(g_0092719c_0.menu, 17, a0->f_4, r, 0);
    g_0092719c_0.menu->state = (menu_state)20;
}

extern menu_messages g_00927400_0;

void fn_00927400(menu_caller* a0) {
    dialog_request r;
    r.id = 0;
    fn_00bc87a0(r.text, fn_008f5b1c(g_00927400_0.menu, g_00927400_0.number[15]));
    fn_008f8be4(g_00927400_0.menu, 17, a0->f_4, r, 0);
    g_00927400_0.menu->state = (menu_state)14;
}

extern menu_messages g_009268ec_0;
extern menu_task* g_009268ec_1[];
extern u32 g_009268ec_2[];

void fn_009268ec(menu_caller* a0) {
    dialog_request r;
    r.id = 0;
    fn_00bc87a0(r.text, fn_008f5b1c(g_009268ec_0.menu, g_009268ec_0.number[25]));
    fn_008f8be4(g_009268ec_0.menu, 17, a0->f_4, r, 0);
    g_009268ec_0.menu->state = (menu_state)29;
    fn_00bc80c0((*g_009268ec_1)->f_78, *g_009268ec_2);
}

extern menu_messages g_00926a2c_0;
extern menu_task* g_00926a2c_1[];
extern u32 g_00926a2c_2[];

void fn_00926a2c(menu_caller* a0) {
    dialog_request r;
    r.id = 0;
    fn_00bc87a0(r.text, fn_008f5b1c(g_00926a2c_0.menu, g_00926a2c_0.number[23]));
    fn_008f8be4(g_00926a2c_0.menu, 17, a0->f_4, r, 0);
    g_00926a2c_0.menu->state = (menu_state)26;
    fn_00bc80c0((*g_00926a2c_1)->f_78, *g_00926a2c_2);
}

extern menu_messages g_009272c0_0;
extern menu_task* g_009272c0_1[];
extern u32 g_009272c0_2[];

void fn_009272c0(menu_caller* a0) {
    dialog_request r;
    r.id = 0;
    fn_00bc87a0(r.text, fn_008f5b1c(g_009272c0_0.menu, g_009272c0_0.number[12]));
    fn_008f8be4(g_009272c0_0.menu, 17, a0->f_4, r, 0);
    g_009272c0_0.menu->state = (menu_state)10;
    fn_00bc80c0((*g_009272c0_1)->f_78, *g_009272c0_2);
}

extern menu_messages g_00926b6c_0;

void fn_00926b6c(menu_caller* a0) {
    dialog_request r;
    r.id = 0;
    fn_00bc87a0(r.text, fn_008f5b1c(g_00926b6c_0.menu, g_00926b6c_0.number[21]));
    fn_008f8be4(g_00926b6c_0.menu, 1, a0->f_4, r, 3);
    net_menu* m = g_00926b6c_0.menu;
    m->state = (menu_state)24;
    fn_008f593c(m, fn_008f5b1c(m, g_00926b6c_0.number[22]));
}

extern menu_messages g_00926cb0_0;

void fn_00926cb0(menu_caller* a0) {
    dialog_request r;
    r.id = 0;
    fn_00bc87a0(r.text, fn_008f5b1c(g_00926cb0_0.menu, g_00926cb0_0.number[20]));
    fn_008f8be4(g_00926cb0_0.menu, 0, a0->f_4, r, 3);
    net_menu* m = g_00926cb0_0.menu;
    m->state = (menu_state)23;
    fn_008f593c(m, fn_008f5b1c(m, g_00926cb0_0.number[6]));
}

extern menu_messages g_0092782c_0;

void fn_0092782c(menu_caller* a0) {
    dialog_request r;
    r.id = 0;
    fn_00bc87a0(r.text, fn_008f5b1c(g_0092782c_0.menu, g_0092782c_0.number[8]));
    fn_008f8be4(g_0092782c_0.menu, 1, a0->f_4, r, 3);
    net_menu* m = g_0092782c_0.menu;
    m->state = (menu_state)8;
    fn_008f593c(m, fn_008f5b1c(m, g_0092782c_0.number[9]));
}

extern menu_messages g_00927970_0;

void fn_00927970(menu_caller* a0) {
    dialog_request r;
    r.id = 0;
    fn_00bc87a0(r.text, fn_008f5b1c(g_00927970_0.menu, g_00927970_0.number[16]));
    fn_008f8be4(g_00927970_0.menu, 2, a0->f_4, r, 3);
    net_menu* m = g_00927970_0.menu;
    m->state = (menu_state)16;
    fn_008f593c(m, fn_008f5b1c(m, g_00927970_0.number[17]));
}

extern menu_messages g_00927ab4_0;

void fn_00927ab4(menu_caller* a0) {
    dialog_request r;
    r.id = 0;
    fn_00bc87a0(r.text, fn_008f5b1c(g_00927ab4_0.menu, g_00927ab4_0.number[10]));
    fn_008f8be4(g_00927ab4_0.menu, 9, a0->f_4, r, 3);
    net_menu* m = g_00927ab4_0.menu;
    m->state = (menu_state)9;
    fn_008f593c(m, fn_008f5b1c(m, g_00927ab4_0.number[11]));
}

extern menu_messages g_0092703c_0;
extern menu_task* g_0092703c_1[];
extern u32 g_0092703c_2[];

void fn_0092703c(menu_caller* a0) {
    dialog_request r;
    r.id = 0;
    fn_00bc87a0(r.text, fn_008f5b1c(g_0092703c_0.menu, g_0092703c_0.number[5]));
    fn_008f8be4(g_0092703c_0.menu, 0, a0->f_4, r, 3);
    net_menu* m = g_0092703c_0.menu;
    m->state = (menu_state)5;
    fn_008f593c(m, fn_008f5b1c(m, g_0092703c_0.number[6]));
    fn_00bc80c0((*g_0092703c_1)->f_78, *g_0092703c_2);
}

extern menu_messages g_00927524_0;
extern menu_task* g_00927524_1[];
extern u32 g_00927524_2[];

void fn_00927524(menu_caller* a0) {
    dialog_request r;
    r.id = 0;
    fn_00bc87a0(r.text, fn_008f5b1c(g_00927524_0.menu, g_00927524_0.number[13]));
    fn_008f8be4(g_00927524_0.menu, 0, a0->f_4, r, 3);
    net_menu* m = g_00927524_0.menu;
    m->state = (menu_state)13;
    fn_008f593c(m, fn_008f5b1c(m, g_00927524_0.number[14]));
    fn_00bc80c0((*g_00927524_1)->f_78, *g_00927524_2);
}

}
