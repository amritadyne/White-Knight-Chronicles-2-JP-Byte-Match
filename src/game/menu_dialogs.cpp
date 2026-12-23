// Dialogs of the game's menus: each fills in a request and hands it on by value.
#include "wkc2.h"

struct dialog_menu;

extern "C" {

void fn_00bc2f30(void* to, int byte, unsigned size);    // memset
char* fn_00bc31f0(char* to, const char* from);           // strcpy

}

struct menu_dialog {
    u32 id;
    u16 f_4;
    u16 f_6;
    u16 f_8;
    u16 first;
    char text[512];
    char names[2][128];

    menu_dialog() : id(0), f_4(0), f_6(0), f_8(0), first(0) {
        fn_00bc2f30(text, 0, 512);
        for (int i = 0; i < 2; i++) fn_00bc2f30(names[i], 0, 128);
    }
};

struct menu_unit {
    char pad_0[36];
    dialog_menu* menu;
    char pad_28[368];
    u32 f_198;
    char pad_19c[14408];
    u32 f_39e4;
};

struct dialog_caller {
    u32 f_0;
    u32 f_4;
};

struct dialog_texts_a {
    char pad_0[200];
    u32 number;
};

struct dialog_texts_b {
    char pad_0[76];
    u32 number;
};

struct dialog_owner {
    char pad_0[604];
    dialog_menu* f_25c;
    char pad_260[4868];
    u32 f_1564;
};

// a record of 164 bytes
struct flagged_record {
    u32 f_0;
    char pad_4[102];
    u8 on;
    char pad_6b[57];
};

extern "C" {

extern dialog_texts_a g_00793e98_0;
extern dialog_texts_b g_007b93fc_0;

const char* fn_006ae4f0(dialog_menu* m, u32 number);
const char* fn_006ae584(dialog_menu* m, int name);
void fn_006ab61c(dialog_menu* m, int a1);
void fn_006bc26c(dialog_menu* m);
void fn_006be530(dialog_menu* m, int kind, u32 owner, menu_dialog d, int a4);
void fn_0072d7fc(dialog_menu* m, menu_dialog d);

static int __attribute__((noinline)) stub_003f6a50(void* p0, u8 p1, flagged_record p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "m"(p2)); return r; }

void fn_00793e98(menu_unit* a0, dialog_caller* a1) {
    menu_dialog d;
    d.id = 1;
    d.first = 0;
    fn_00bc31f0(d.text, fn_006ae4f0(a0->menu, g_00793e98_0.number));
    fn_00bc31f0(d.names[0], fn_006ae584(a0->menu, 0));
    fn_00bc31f0(d.names[1], fn_006ae584(a0->menu, 1));
    fn_006be530(a0->menu, 6, a1->f_4, d, 0);
    fn_006bc26c(a0->menu);
    a0->f_198 |= 8;
}

void fn_007b93fc(menu_unit* a0, dialog_caller* a1) {
    menu_dialog d;
    d.id = 1;
    d.first = 0;
    fn_00bc31f0(d.text, fn_006ae4f0(a0->menu, g_007b93fc_0.number));
    fn_00bc31f0(d.names[0], fn_006ae584(a0->menu, 0));
    fn_00bc31f0(d.names[1], fn_006ae584(a0->menu, 1));
    fn_006be530(a0->menu, 50, a1->f_4, d, 0);
    fn_006bc26c(a0->menu);
    a0->f_39e4 |= 4;
}

void fn_00773048(menu_unit* a0, int a1, dialog_caller* a2, const char* text) {
    menu_dialog d;
    d.id = 1;
    d.first = 1;
    fn_00bc31f0(d.text, text);
    fn_00bc31f0(d.names[0], fn_006ae584(a0->menu, 0));
    fn_00bc31f0(d.names[1], fn_006ae584(a0->menu, 1));
    fn_006ab61c(a0->menu, 1);
    fn_006be530(a0->menu, 39, a2->f_4, d, 1);
}

void fn_006b0378(dialog_owner* a0, menu_dialog d) {
    a0->f_1564 = d.id;
    d.id = a0->f_1564;
    fn_0072d7fc(a0->f_25c, d);
}

void fn_003f6c98(void* a0, u8 a1, flagged_record r) {
    r.on = 1;
    stub_003f6a50(a0, a1, r);
}

void fn_003f6d4c(void* a0, u8 a1, flagged_record r) {
    r.on = 0;
    stub_003f6a50(a0, a1, r);
}

}
