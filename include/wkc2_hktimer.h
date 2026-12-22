/* Havok's HK_TIMER_BEGIN/END, for lift.py's timer_blocks: if the thread's
 * monitor stream has room, write the timer's name and the time base at its
 * end and move the end on by N bytes (HK_TIMER_LIST: two names, 16 bytes). Kept out of wkc2.h for the reason
 * given in wkc2_bf64.h (more declarations change GCC's operand order in
 * other files: fn_0001c894, fn_0097e664, fn_00a9407c). */
#ifndef WKC2_HKTIMER_H
#define WKC2_HKTIMER_H
typedef struct hk_mon_stream { char pad_0[16]; char* m_end; char pad_14[28]; char* m_capacityMinus16; } hk_mon_stream;
typedef struct hk_timer_cmd { const char* m_name; u32 m_time0; } hk_timer_cmd;
typedef struct hk_timer_list_cmd { const char* m_name; u32 m_time0; u32 m_time1; const char* m_name2; } hk_timer_list_cmd;
#define HK_TIMER(S, NAME, N) do { hk_mon_stream* hk_s_ = &(S); if (hk_s_->m_capacityMinus16 > hk_s_->m_end) { \
    hk_timer_cmd* hk_h_ = (hk_timer_cmd*)hk_s_->m_end; u32 hk_t_; hk_h_->m_name = (const char*)(NAME); \
    __asm__ volatile ("mftb %0" : "=r"(hk_t_)); hk_h_->m_time0 = hk_t_; hk_s_->m_end = (char*)hk_h_ + (N); } } while (0)
#define HK_TIMER_LIST(S, NAME, NAME2) do { hk_mon_stream* hk_s_ = &(S); if (hk_s_->m_capacityMinus16 > hk_s_->m_end) { \
    hk_timer_list_cmd* hk_h_ = (hk_timer_list_cmd*)hk_s_->m_end; u32 hk_t_; hk_h_->m_name = (const char*)(NAME); \
    hk_h_->m_name2 = (const char*)(NAME2); __asm__ volatile ("mftb %0" : "=r"(hk_t_)); hk_h_->m_time0 = hk_t_; \
    hk_s_->m_end = (char*)hk_h_ + 16; } } while (0)
#endif
