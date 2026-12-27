from dlv import *
import itertools,sys
z=open(S+'/dl_ffi/dl.c').read(); o=fun(z,'fn_00b9d070'); V=[]; N=[]
FP='fp = (u64*)(u32)*(u64*)sp; '
W=[FP+'if (fp != 0) { u64 lim = H->size; do { if (mparams.pos + 8 > lim) break; mparams.pos += 4; *p++ = (u32)fp[2]; fp = (u64*)(u32)fp[0]; } while (fp != 0); }',
FP+'if (fp != 0) { u64 lim = H->size; while (mparams.pos + 8 <= lim) { mparams.pos += 4; *p++ = (u32)fp[2]; fp = (u64*)(u32)fp[0]; if (fp == 0) break; } }',
FP+'if (fp != 0) { struct trace_head* h = H; while (mparams.pos + 8 <= h->size) { mparams.pos += 4; *p++ = (u32)fp[2]; fp = (u64*)(u32)fp[0]; if (fp == 0) break; } }',
FP+'if (fp != 0) { u64 lim = H->size, q = mparams.pos; while (q + 8 <= lim) { q += 4; *p++ = (u32)fp[2]; fp = (u64*)(u32)fp[0]; if (fp == 0) break; } mparams.pos = q; }',
FP+'if (fp != 0) { u64 lim = H->size, q = mparams.pos; do { if (q + 8 > lim) break; q += 4; *p++ = (u32)fp[2]; fp = (u64*)(u32)fp[0]; } while (fp != 0); mparams.pos = q; }',
FP+'{ u64 lim = H->size; while (fp != 0 && mparams.pos + 8 <= lim) { *p++ = (u32)fp[2]; fp = (u64*)(u32)fp[0]; mparams.pos += 4; } }',
FP+'while (fp != 0 && mparams.pos + 8 <= H->size) { *p++ = (u32)fp[2]; fp = (u64*)(u32)fp[0]; mparams.pos += 4; }']
UU='if (sys_lwmutex_unlock(&MX->mutex)) ABORT;'
E0='if (H == 0 || g_0157f5cc_ == 0) goto out; if (H->enabled != 0) goto go; out: '+UU+' return; go: if (mparams.pos + 32 >= H->size) { if (H->wrap == 0) goto out; mparams.pos = 0; } BODY goto out;'
E1='if (H != 0 && g_0157f5cc_ != 0 && __builtin_expect(H->enabled != 0, 0)) { if (mparams.pos + 32 >= H->size) { if (H->wrap == 0) goto out; mparams.pos = 0; } BODY } out: '+UU
E2='if (H == 0 || g_0157f5cc_ == 0 || __builtin_expect(H->enabled == 0, 1)) goto out; if (mparams.pos + 32 >= H->size) { if (H->wrap == 0) goto out; mparams.pos = 0; } BODY out: '+UU
E3='int on = 0; if (H != 0 && g_0157f5cc_ != 0) on = H->enabled != 0; if (on) { if (mparams.pos + 32 >= H->size) { if (H->wrap == 0) goto out; mparams.pos = 0; } BODY } out: '+UU
E4='if (H != 0) { if (g_0157f5cc_ != 0) { if (H->enabled) { if (mparams.pos + 32 >= H->size) { if (H->wrap == 0) goto out; mparams.pos = 0; } BODY goto out; } } } out: '+UU
E=E0
LOOP='while (s != 0) { mchunkptr q = align_as_chunk(s->base); while (segment_holds(s, q) && q != FL->top && q->head != FENCEPOST_HEAD) { if (!cinuse(q)) foot -= chunksize(q); q = next_chunk(q); } s = s->next; }'
IU='if (is_initialized(FL)) { msegmentptr s = &SG->seg; used = FL->footprint; foot = used - (FL->topsize + TOP_FOOT_SIZE); LOOP }'
B='__asm__ volatile ("mftb %0" : "=r"(tb)); sys_ppu_thread_get_id(&id); IU p = (u32*)(g_0157f5cc_ + (u32)mparams.pos); mparams.pos += 32; *p++ = tb; *p++ = id; *p++ = op; *p++ = (u32)old; *p++ = bytes; *p++ = (u32)mem; *p++ = used; *p++ = foot; __asm__ volatile ("mr %0,1" : "=r"(sp)); WALK *p = 0; mparams.pos += 4; H->used = mparams.pos;'
def mk(w,sig,mx,sg,fl):
    x='void fn_00b9d070(%s, size_t bytes, void* mem, int op, void* old) { %s u64 id, tb; u32 sp; size_t used = 0, foot = 0; u32* p; u64* fp; '%sig+E.replace('BODY',B.replace('IU',IU).replace('LOOP',LOOP).replace('WALK',w))+' }'
    return z.replace(o,re.sub(r'\bH\b','g_0157f5c8_',x).replace('MX',mx).replace('SG',sg).replace('FL',fl))
S1=('mstate a','mstate b = a;'); S2=('mspace a0','mstate a = (mstate)a0; mstate b = a;'); S3=('size_t a0','mstate a = (mstate)a0; mstate b = (mstate)a0;')
for i,w in enumerate(W): V.append(mk(w,S1,'a','a','a')); N.append(('w',i))
for i,e in enumerate((E0,E1,E2,E3,E4)): E=e; V.append(mk(W[-1],S1,'a','a','a')); N.append(('e',i))
r=go('00b9d070',V,1200); print([(s,N[i]) for s,i in r])
