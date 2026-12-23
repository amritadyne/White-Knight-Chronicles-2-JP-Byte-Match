// Sets an object's value and its counted reference.
#include "wkc2.h"

struct counted;

extern "C" {

void fn_00b2decc(counted*);
void fn_00b2df78(counted*);

}

struct counted_ref {
    counted* p;
    counted_ref& operator=(const counted_ref& o) {
        if (this != &o) {
            if (p) {
                fn_00b2decc(p);
                p = 0;
            }
            p = o.p;
            if (p) fn_00b2df78(p);
        }
        return *this;
    }
};

struct counted_value {
    u32 value;
    counted_ref ref;
};

extern "C" {



struct value_owner_00af8ab0 {
    char pad_0[92];
    counted_value v;
};

void fn_00af8ab0(value_owner_00af8ab0* s, const counted_value* o) {
    s->v.value = o->value;
    s->v.ref = o->ref;
}

struct value_owner_00af8e30 {
    char pad_0[108];
    counted_value v;
};

void fn_00af8e30(value_owner_00af8e30* s, const counted_value* o) {
    s->v.value = o->value;
    s->v.ref = o->ref;
}

struct value_owner_00af8eb0 {
    char pad_0[100];
    counted_value v;
};

void fn_00af8eb0(value_owner_00af8eb0* s, const counted_value* o) {
    s->v.value = o->value;
    s->v.ref = o->ref;
}

struct value_owner_00af9374 {
    char pad_0[60];
    counted_value v;
};

void fn_00af9374(value_owner_00af9374* s, const counted_value* o) {
    s->v.value = o->value;
    s->v.ref = o->ref;
}

struct value_owner_00af93f4 {
    char pad_0[124];
    counted_value v;
};

void fn_00af93f4(value_owner_00af93f4* s, const counted_value* o) {
    s->v.value = o->value;
    s->v.ref = o->ref;
}

struct value_owner_00af9474 {
    char pad_0[84];
    counted_value v;
};

void fn_00af9474(value_owner_00af9474* s, const counted_value* o) {
    s->v.value = o->value;
    s->v.ref = o->ref;
}

}
