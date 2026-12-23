// Sets one value of a table of bytes, rows of eight, or of the first three at once.
#include "wkc2.h"

// The bytes are in a member of their own: at offset 16 GCC would fold their
// offset into the index.
struct byte_rows {
    u8 f_0;
    u8 v[800];
};

extern "C" {

struct wide_table_0039accc {
    char pad_0[8];
    u8 v[800];
};

void fn_0039accc(wide_table_0039accc* s, u8 column, u8 value, int row_) {
    u8 i = column - 1;
    u8 row = row_;
    if (row == 3) {
        s->v[208 + i] = value;
        s->v[216 + i] = value;
        s->v[224 + i] = value;
    } else {
        s->v[208 + i + row * 8] = value;
    }
}

struct wide_table_0039ec7c {
    char pad_0[14];
    u8 v[800];
};

void fn_0039ec7c(wide_table_0039ec7c* s, u8 column, u8 value, int row_) {
    u8 i = column - 1;
    u8 row = row_;
    if (row == 3) {
        s->v[752 + i] = value;
        s->v[760 + i] = value;
        s->v[768 + i] = value;
    } else {
        s->v[752 + i + row * 8] = value;
    }
}

struct wide_table_0039edd4 {
    char pad_0[6];
    u8 v[800];
};

void fn_0039edd4(wide_table_0039edd4* s, u8 column, u8 value, int row_) {
    u8 i = column - 1;
    u8 row = row_;
    if (row == 3) {
        s->v[784 + i] = value;
        s->v[792 + i] = value;
        s->v[800 + i] = value;
    } else {
        s->v[784 + i + row * 8] = value;
    }
}

struct wide_table_0039a23c {
    char pad_0[15];
    byte_rows rows;
};

void fn_0039a23c(wide_table_0039a23c* s, u8 column, u8 value, int row_) {
    u8 i = column - 1;
    u8 row = row_;
    if (row == 3) {
        s->rows.v[128 + i] = value;
        s->rows.v[132 + i] = value;
        s->rows.v[136 + i] = value;
    } else {
        s->rows.v[128 + i + row * 4] = value;
    }
}

struct wide_table_0039ab08 {
    char pad_0[15];
    byte_rows rows;
};

void fn_0039ab08(wide_table_0039ab08* s, u8 column, u8 value, int row_) {
    u8 i = column - 1;
    u8 row = row_;
    if (row == 3) {
        s->rows.v[176 + i] = value;
        s->rows.v[184 + i] = value;
        s->rows.v[192 + i] = value;
    } else {
        s->rows.v[176 + i + row * 8] = value;
    }
}

}
