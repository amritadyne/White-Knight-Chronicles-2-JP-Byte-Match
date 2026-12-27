from pad import *
z=open(S+'/dl_ffi/dl_m5.c').read(); i=z.index('void fn_00b9cfbc(void) {'); H=z[:i]
B='if (*once == 0) { if (sys_lwmutex_lock(LK, 0)) ABORT; if (*once == 0) { fn(); *once = 2; } if (sys_lwmutex_unlock(LK)) ABORT; }'
V=[];N=[]
D={'arr':'static u32 g_l[6];','st':'struct lk { u32 a[6]; }; static struct lk g_l;','ptr':'struct lk { u32 a[6]; }; extern struct lk* g_l;','ext':'extern u32 g_l[];'}
for d,x in D.items():
  for sig in ('int* once, void (*fn)(void)','volatile int* once, void (*fn)(void)','int* once, int (*fn)(void)','void* o, void (*fn)(void)'):
    for b in (B,B.replace('fn(); *once = 2;','(*fn)(); *once = 2;'),B.replace('*once == 0) { if (sys','!*once) { if (sys'),B.replace('if (sys_lwmutex_lock(LK, 0)) ABORT;','{ int r = sys_lwmutex_lock(LK, 0); if (r) ABORT; }')):
      b=('int* once = (int*)o; ' if 'void* o,' in sig else '')+b
      V.append(H+x+'\nvoid fn_00b9c544(%s) { %s }\n'%(sig,b.replace('LK','&g_l' if d=='st' else 'g_l'))); N.append((d,sig[:10],b[:12]))
r=gos('00b9c544',V,400); print([(s,s2)+N[k] for s,s2,k in r][:5])
