// Adds to one of the four totals kept with the save, up to 999,999,999.
#include "wkc2.h"

struct totals_file {
    char pad_0[264];
    void* f_108;
};

struct totals_owner {
    char pad_0[8];
    totals_file* file;
};

struct game_state {
    char pad_0[108];
    totals_owner* owner;
};

struct state_holder {
    game_state* state;
};

struct total_ids {
    u32 id[8];
};

extern "C" {

extern state_holder g_state_holder;
extern total_ids g_total_ids;
int fn_003d84fc(void*, u32, int);

static inline void set_total(int i, u32 n) {
    totals_owner* c = g_state_holder.state->owner;
    if (!c) return;
    if (!c->file) return;
    if (!c->file->f_108) return;
    if (n > 999999999) n = 999999999;
    fn_003d84fc(c->file->f_108, g_total_ids.id[i], n);
}

static __attribute__((noinline)) int stub_00413d4c(void) { int r; __asm__ volatile ("" : "=r"(r)); return r; }
static __attribute__((noinline)) int stub_00413dbc(void) { int r; __asm__ volatile ("" : "=r"(r)); return r; }
static __attribute__((noinline)) int stub_00413e9c(void) { int r; __asm__ volatile ("" : "=r"(r)); return r; }
static __attribute__((noinline)) int stub_00413f0c(void) { int r; __asm__ volatile ("" : "=r"(r)); return r; }
static __attribute__((noinline)) int stub_00413f7c(void) { int r; __asm__ volatile ("" : "=r"(r)); return r; }
static __attribute__((noinline)) int stub_00413fec(void) { int r; __asm__ volatile ("" : "=r"(r)); return r; }

void fn_00416244(int a0, int a1) { set_total(0, stub_00413d4c() + a1); }

void fn_004162d8(int a0, int a1) { set_total(1, stub_00413dbc() + a1); }

void fn_00416444(int a0, int a1) { set_total(3, stub_00413e9c() + a1); }

void fn_004164d8(int a0, int a1) { set_total(4, stub_00413f0c() + a1); }

void fn_0041656c(int a0, int a1) { set_total(5, stub_00413f7c() + a1); }

void fn_00416600(int a0, int a1) { set_total(6, stub_00413fec() + a1); }

}
