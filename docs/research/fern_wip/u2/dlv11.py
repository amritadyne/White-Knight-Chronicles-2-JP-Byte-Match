from dlv import *
import itertools,sys
z=open(S+'/dl_ffi/dl.c').read(); o=fun(z,'fn_00b9d070'); V=[]; N=[]
W=['fp = (u64*)(u32)*(u64*)sp; while (fp != 0) { u64 n = mparams.pos + 4; if (n + 4 > H->size) break; mparams.pos = n; *p++ = (u32)fp[2]; fp = (u64*)(u32)fp[0]; }',
 'fp = (u64*)(u32)*(u64*)sp; while (fp != 0 && mparams.pos + 8 <= H->size) { *p++ = (u32)fp[2]; fp = (u64*)(u32)fp[0]; mparams.pos += 4; }',
 'fp = (u64*)(u32)*(u64*)sp; while (fp != 0) { mparams.pos += 4; if (mparams.pos + 4 > H->size) { mparams.pos -= 4; break; } *p++ = (u32)fp[2]; fp = (u64*)(u32)fp[0]; }',
 'fp = (u64*)(u32)*(u64*)sp; while (fp != 0 && mparams.pos + 8 <= H->size) { mparams.pos += 4; *p++ = (u32)fp[2]; fp = (u64*)(u32)fp[0]; }',
 'fp = (u64*)(u32)*(u64*)sp; if (fp != 0) do { if (mparams.pos + 8 > H->size) break; mparams.pos += 4; *p++ = (u32)fp[2]; fp = (u64*)(u32)fp[0]; } while (fp != 0);',
 '{ u64 a = *(u64*)sp; while ((u32)a != 0 && mparams.pos + 8 <= H->size) { fp = (u64*)(u32)a; *p++ = (u32)fp[2]; a = fp[0]; mparams.pos += 4; } }']
E='if (H != 0 && g_0157f5cc_ != 0) { if (H->enabled == 0) { out: if (sys_lwmutex_unlock(&MX->mutex)) ABORT; return; } if (mparams.pos + 32 >= H->size) { if (H->wrap == 0) goto out; mparams.pos = 0; } BODY } goto out;'
LOOP='while (s != 0) { mchunkptr q = align_as_chunk(s->base); while (segment_holds(s, q) && q != FL->top && q->head != FENCEPOST_HEAD) { if (!cinuse(q)) foot -= chunksize(q); q = next_chunk(q); } s = s->next; }'
IU='if (is_initialized(FL)) { msegmentptr s = &SG->seg; used = FL->footprint; foot = used - (FL->topsize + TOP_FOOT_SIZE); LOOP }'
B='__asm__ volatile ("mftb %0" : "=r"(tb)); sys_ppu_thread_get_id(&id); IU p = (u32*)(g_0157f5cc_ + (u32)mparams.pos); mparams.pos += 32; *p++ = tb; *p++ = id; *p++ = op; *p++ = (u32)old; *p++ = bytes; *p++ = (u32)mem; *p++ = used; *p++ = foot; __asm__ volatile ("mr %0,1" : "=r"(sp)); WALK *p = 0; mparams.pos += 4; H->used = mparams.pos;'
def mk(w,sig,mx,sg,fl):
    x='void fn_00b9d070(%s, size_t bytes, void* mem, int op, void* old) { %s u64 id, tb; u32 sp; size_t used = 0, foot = 0; u32* p; u64* fp; '%sig+E.replace('BODY',B.replace('IU',IU).replace('LOOP',LOOP).replace('WALK',w))+' }'
    return z.replace(o,re.sub(r'\bH\b','g_0157f5c8_',x).replace('MX',mx).replace('SG',sg).replace('FL',fl))
S1=('mstate a','mstate b = a;'); S2=('mspace a0','mstate a = (mstate)a0; mstate b = a;'); S3=('size_t a0','mstate a = (mstate)a0; mstate b = (mstate)a0;')
for i,w in enumerate(W): V.append(mk(w,S1,'a','a','a')); N.append(i)
for k,s in enumerate((S1,S2,S3)):
    for t in ('abb','aba','aab','baa','bab','bba'): V.append(mk(W[0],s,*t)); N.append((k,t))
r=go('00b9d070',V,1200); print([(s,N[i]) for s,i in r])
