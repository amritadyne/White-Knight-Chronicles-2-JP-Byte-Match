// Sets one value of a table of four rows, or of the first three at once.
#include "wkc2.h"

extern "C" {



struct table_0039922c {
    char pad_0[10];
    u16 v[400];
};

void fn_0039922c(table_0039922c* s, u8 column, u16 value, int row_) {
    u8 i = column - 1;
    u8 row = row_;
    if (row == 3) {
        s->v[40 + i] = value;
        s->v[42 + i] = value;
        s->v[44 + i] = value;
    } else {
        s->v[40 + i + row * 2] = value;
    }
}

struct table_00399898 {
    char pad_0[8];
    u16 v[400];
};

void fn_00399898(table_00399898* s, u8 column, u16 value, int row_) {
    u8 i = column - 1;
    u8 row = row_;
    if (row == 3) {
        s->v[56 + i] = value;
        s->v[58 + i] = value;
        s->v[60 + i] = value;
    } else {
        s->v[56 + i + row * 2] = value;
    }
}

struct table_00399d2c {
    char pad_0[4];
    u16 v[400];
};

void fn_00399d2c(table_00399d2c* s, u8 column, u16 value, int row_) {
    u8 i = column - 1;
    u8 row = row_;
    if (row == 3) {
        s->v[64 + i] = value;
        s->v[66 + i] = value;
        s->v[68 + i] = value;
    } else {
        s->v[64 + i + row * 2] = value;
    }
}

struct table_0039da0c {
    char pad_0[6];
    u16 v[400];
};

void fn_0039da0c(table_0039da0c* s, u8 column, u16 value, int row_) {
    u8 i = column - 1;
    u8 row = row_;
    if (row == 3) {
        s->v[344 + i] = value;
        s->v[346 + i] = value;
        s->v[348 + i] = value;
    } else {
        s->v[344 + i + row * 2] = value;
    }
}

struct table_0039dea0 {
    char pad_0[2];
    u16 v[400];
};

void fn_0039dea0(table_0039dea0* s, u8 column, u16 value, int row_) {
    u8 i = column - 1;
    u8 row = row_;
    if (row == 3) {
        s->v[352 + i] = value;
        s->v[354 + i] = value;
        s->v[356 + i] = value;
    } else {
        s->v[352 + i + row * 2] = value;
    }
}

}
