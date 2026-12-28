#include "wkc2.h"
struct gcm_ctx_00b8d04c { u32* beg; u32* end; u32* cur; int (*cb)(gcm_ctx_00b8d04c*, u32); };
static inline void put2(gcm_ctx_00b8d04c* c_, u32 a, u32 b) { u32* p_ = c_->cur; p_[0] = a; p_[1] = b; c_->cur = p_ + 2; }
extern "C" void fn_00b8d04c(gcm_ctx_00b8d04c* c_, u32 a, u32 b) { if (c_->cur + 4 > c_->end) { if (c_->cb(c_, 4) != 0) return; } u32* p_ = c_->cur; p_[0] = 0x40064; p_[1] = (a << 4) & 0xff0; c_->cur = p_ + 2; p_ = c_->cur; p_[0] = 0x4006c; p_[1] = b; c_->cur = p_ + 2; }
// as .fn_00b8d04c 00b8d04c
