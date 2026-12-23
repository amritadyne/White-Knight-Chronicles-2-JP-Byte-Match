#include "wkc2.h"
static inline void clr(void* q, u32 n) { char* p = (char*)q; for (u32 i = 0; i < n; i++) p[i] = 0; }
static inline void clr2(void* q, int n) { char* p = (char*)q; for (int i = 0; i < n; i++) p[i] = 0; }
struct P_00c177d4 { void* a; void* b; u32 c; u32 d; void clear() __asm__("fn_00c176e0"); void init(void** l, void** i, u32 n) __asm__("fn_00c176f8"); };
struct Q_00c177d4 : P_00c177d4 { char m_items[8192]; char m_list[3084]; int m_pad; void* m_pi; void* m_pl; };
extern "C" void fn_00c177d4(Q_00c177d4* self)
{
    self->clear();
    { char* p = self->m_items; for (u32 i = 0; i < 8192; i++) p[i] = 0; }
    { char* p = self->m_list; for (u32 i = 0; i < 3084; i++) p[i] = 0; }
    self->m_pl = self->m_list; self->m_pi = self->m_items;
    self->init(&self->m_pl, &self->m_pi, 512);
}
struct P_00c1798c { void* a; void* b; u32 c; u32 d; void clear() __asm__("fn_00c17898"); void init(void** l, void** i, u32 n) __asm__("fn_00c178b0"); };
struct Q_00c1798c : P_00c1798c { char m_items[6144]; char m_list[3084]; int m_pad; void* m_pi; void* m_pl; };
extern "C" void fn_00c1798c(Q_00c1798c* self)
{
    self->clear();
    { char* p = self->m_items; for (u32 i = 0; i < 6144; i++) p[i] = 0; }
    { char* p = self->m_list; for (u32 i = 0; i < 3084; i++) p[i] = 0; }
    self->m_pl = self->m_list; self->m_pi = self->m_items;
    self->init(&self->m_pl, &self->m_pi, 512);
}
struct P_00c1b3b4 { void* a; void* b; u32 c; u32 d; void clear() __asm__("fn_00c1b2c0"); void init(void** l, void** i, u32 n) __asm__("fn_00c1b2d8"); };
struct Q_00c1b3b4 : P_00c1b3b4 { char m_items[3072]; char m_list[1548]; int m_pad; void* m_pi; void* m_pl; };
extern "C" void fn_00c1b3b4(Q_00c1b3b4* self)
{
    self->clear();
    { char* p = self->m_items; for (u32 i = 0; i < 3072; i++) p[i] = 0; }
    { char* p = self->m_list; for (u32 i = 0; i < 1548; i++) p[i] = 0; }
    self->m_pl = self->m_list; self->m_pi = self->m_items;
    self->init(&self->m_pl, &self->m_pi, 256);
}
struct P_00c1b56c { void* a; void* b; u32 c; u32 d; void clear() __asm__("fn_00c1b478"); void init(void** l, void** i, u32 n) __asm__("fn_00c1b490"); };
struct Q_00c1b56c : P_00c1b56c { char m_items[5120]; char m_list[1548]; int m_pad; void* m_pi; void* m_pl; };
extern "C" void fn_00c1b56c(Q_00c1b56c* self)
{
    self->clear();
    { char* p = self->m_items; for (u32 i = 0; i < 5120; i++) p[i] = 0; }
    { char* p = self->m_list; for (u32 i = 0; i < 1548; i++) p[i] = 0; }
    self->m_pl = self->m_list; self->m_pi = self->m_items;
    self->init(&self->m_pl, &self->m_pi, 256);
}
struct P_00c1b630 { void* a; void* b; u32 c; u32 d; void clear() __asm__("fn_00c1b478"); void init(void** l, void** i, u32 n) __asm__("fn_00c1b490"); };
struct Q_00c1b630 : P_00c1b630 { char m_items[20480]; char m_list[6156]; int m_pad; void* m_pi; void* m_pl; };
extern "C" void fn_00c1b630(Q_00c1b630* self)
{
    self->clear();
    { char* p = self->m_items; for (u32 i = 0; i < 20480; i++) p[i] = 0; }
    { char* p = self->m_list; for (u32 i = 0; i < 6156; i++) p[i] = 0; }
    self->m_pl = self->m_list; self->m_pi = self->m_items;
    self->init(&self->m_pl, &self->m_pi, 1024);
}
