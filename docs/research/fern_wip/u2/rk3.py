s0=open(__import__('os').environ['S']+'/u2/rk1.py').read()
exec(s0[:s0.index("rcv='''")])
V=[]
import itertools
def sce(n):  # result as int
    return sc('sc%d'%n,n)
h='''#include "wkc2.h"
extern "C" { int fn_00bcc1d0(const char*, ...); int fn_0105af68(u64*, void (*)(u64), PT, int, u32, u64, const char*); int fn_01059468(void*, u32, u8*, int); void fn_00b310d4(u64); }
struct QA { u32 p; int t; char nm[8]; };
struct G { void* s; u32 m_4; void* m_8; u32 q; u64 th; u32 port; u32 m_28; };

G g_01550c28_;
'''
for pt,pc in (('u64','(u32)&g_01550c28_.m_8'),('void*','&g_01550c28_.m_8')):
 for at in ('QA a; a.p = 2; a.t = 1; a.nm[0] = 0;','QA a; a.t = 1; a.p = 2; a.nm[0] = 0;'):
  for od in (0,1):
   for fm in (0,1):
    er=lambda s,v='r':'{ fn_00bcc1d0("%s failed (%%d)\\n", %s); return %s; }'%(s,v,v)
    s1='g_01550c28_.m_8 = g_01550c28_.s; '
    b=(s1+at if od else at+' '+s1)
    b+=' int r = sc4((u32)&g_01550c28_.q, (u32)&a, 0, 8, 128); if (r) '+er('sys_event_queue_create')
    b+=' r = fn_0105af68(&g_01550c28_.th, fn_00b310d4, '+pc+', prio, 65536, 1, "spu_printf_handler"); if (r) '+er('sys_ppu_thread_create')
    b+=' r = sc3((u32)&g_01550c28_.port, 1, 0xfee1deadULL, 134); if (r) '+er('spu_printf_server_initialize: sys_event_port_create')
    b+=' r = sc2(g_01550c28_.port, g_01550c28_.q, 136); if (r) '+er('spu_printf_server_initialize: sys_event_connect ')
    b+=' u8 port = 1; r = fn_01059468(g_01550c28_.m_8, g_01550c28_.q, &port, 0); if (r) fn_00bcc1d0("spu_printf_server_initialize: cellSpursAttachLv2EventQueue failed (%d)\\n", r); return r;'
    V.append(h.replace('PT',pt)+sce(4)+sce(3)+sce(2)+'int f(int prio) { '+b+' }\n// as ._Z1fi 00b30ee8\n')
try2('00b30ee8',V,1800)
