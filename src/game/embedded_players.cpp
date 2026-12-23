// A member object that is told to update only when it is switched on.
#include "wkc2.h"

struct player {
    virtual void vf_0();
    virtual void vf_4();
    virtual void vf_8();
    virtual void vf_c();
    virtual void vf_10();
    virtual void vf_14();
    virtual void vf_18();
    virtual void vf_1c();
    virtual void vf_20();
    virtual void vf_24();
    char pad_4[24];
    bool on;

    inline void run_1(float t);
    inline void run_2(float t);
    inline void run_3(float t);
    inline void run_4(float t);
};

struct player_owner {
    char pad_0[812];
    player p;
};

extern "C" {

int fn_00518b2c(player* p, float t);
int fn_00518c20(player* p, float t);
int fn_00518d14(player* p, float t);
int fn_00518e08(player* p, float t);

}

void player::run_1(float t) {
    if (on) {
        vf_18();
        fn_00518b2c(this, t);
    }
}

void player::run_2(float t) {
    if (on) {
        vf_1c();
        fn_00518c20(this, t);
    }
}

void player::run_3(float t) {
    if (on) {
        vf_20();
        fn_00518d14(this, t);
    }
}

void player::run_4(float t) {
    if (on) {
        vf_24();
        fn_00518e08(this, t);
    }
}

extern "C" {

void fn_0050aafc(player_owner* o, float t) {
    o->p.run_1(t);
}

void fn_0050ab74(player_owner* o, float t) {
    o->p.run_4(t);
}

void fn_0050abec(player_owner* o, float t) {
    o->p.run_3(t);
}

void fn_0050ac64(player_owner* o, float t) {
    o->p.run_2(t);
}

}
