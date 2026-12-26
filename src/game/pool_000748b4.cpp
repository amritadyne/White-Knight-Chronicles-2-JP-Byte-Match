#include "wkc2.h"

extern "C" {

struct bv_ret_s12 { u32 f_0; u32 f_4; u32 f_8; };
bv_ret_s12 fn_0002b48c(int);
void fn_000355f0(void);
void fn_00036b00(void);
int fn_00069e68(u32);
int fn_0006ae5c(u32);
void fn_0006b310(u32);
void fn_00bd91bc(u32, bv_ret_s12, u32);
void fn_00bd927c(u32, bv_ret_s12, u32);
void fn_00bda08c(u32, bv_ret_s12, u32);
void fn_00bda134(u32, bv_ret_s12, u32);

struct unk_000748b4_l;
struct unk_000748b4_l {
    u64 f_0;
    u32 f_8;
    u32 f_c;
    u32 f_10;
    u32 f_14;
    u64 f_18;
    u32 f_20;
    u32 f_24;
    u32 f_28;
    u32 f_2c;
};
struct unk_000748b4_a0 {
    char pad_0[44];
    u32 f_2c;
    u32 f_30;
    u32 f_34;
    u32 f_38;
};
void fn_000748b4(unk_000748b4_a0* a0) {
    fn_0006b310((u32)(a0->f_30));
    fn_00036b00();
    fn_00bd927c((u32)(a0->f_38), fn_0002b48c((int)(2)), (u32)(a0->f_38));
    a0->f_38 = (u32)(0);
    fn_00bd91bc((u32)(a0->f_34), fn_0002b48c((int)(2)), (u32)(a0->f_34));
    a0->f_34 = (u32)(0);
    fn_0006ae5c((u32)(a0->f_30));
    fn_00bda08c((u32)(a0->f_30), fn_0002b48c((int)(2)), (u32)(a0->f_30));
    a0->f_30 = (u32)(0);
    fn_00069e68((u32)(a0->f_2c));
    fn_00bda134((u32)(a0->f_2c), fn_0002b48c((int)(2)), (u32)(a0->f_2c));
    a0->f_2c = (u32)(0);
    fn_000355f0();
}

}
