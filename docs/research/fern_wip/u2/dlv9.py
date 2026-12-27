from dlv import *
import itertools
z=open(S+'/dl_ffi/dl.c').read(); o=fun(z,'fn_00b9d070'); V=[]; N=[]
U='if (sys_lwmutex_unlock(&MX->mutex)) ABORT;'
W=['fp = (u64*)(u32)*(u64*)sp; while (fp != 0) { if (mparams.pos + 8 > H->size) break; mparams.pos += 4; *p++ = (u32)fp[2]; fp = (u64*)(u32)fp[0]; }',
 'fp = (u64*)(u32)*(u64*)sp; while (fp != 0) { if (mparams.pos + 8 <= H->size) { mparams.pos += 4; *p++ = (u32)fp[2]; fp = (u64*)(u32)fp[0]; } else break; }',
 'fp = (u64*)(u32)*(u64*)sp; while (fp != 0) { u64 r = fp[2]; if (mparams.pos + 8 > H->size) break; *p++ = r; fp = (u64*)(u32)fp[0]; mparams.pos += 4; }',
 'fp = (u64*)sp; for (;;) { fp = (u64*)(u32)fp[0]; if (fp == 0) break; if (mparams.pos + 8 > H->size) break; *p++ = (u32)fp[2]; mparams.pos += 4; }',
 'fp = (u64*)sp; while ((fp = (u64*)(u32)fp[0]) != 0 && mparams.pos + 8 <= H->size) { *p++ = (u32)fp[2]; mparams.pos += 4; }']
E=['if (H != 0 && g_0157f5cc_ != 0) { if (H->enabled == 0) { out: U return; } if (mparams.pos + 32 >= H->size) { if (H->wrap == 0) goto out; mparams.pos = 0; } BODY } goto out;',
   'if (H == 0 || g_0157f5cc_ == 0) goto out; if (H->enabled == 0) { out: U return; } if (mparams.pos + 32 >= H->size) { if (H->wrap == 0) goto out; mparams.pos = 0; } BODY goto out;']
IU=['if (is_initialized(m)) { INUSE(m, used) foot = m->footprint; }','if (is_initialized(m)) { foot = inu2(m); used = m->footprint; }','if (is_initialized(m)) { mstate q0 = m; msegmentptr s = &MX->seg; used = m->footprint; foot = used - (m->topsize + TOP_FOOT_SIZE); LOOP }']
LOOP='while (s != 0) { mchunkptr q = align_as_chunk(s->base); while (segment_holds(s, q) && q != m->top && q->head != FENCEPOST_HEAD) { if (!cinuse(q)) foot -= chunksize(q); q = next_chunk(q); } s = s->next; }'
B='__asm__ volatile ("mftb %0" : "=r"(tb)); sys_ppu_thread_get_id(&id); IU p = (u32*)(g_0157f5cc_ + (u32)mparams.pos); mparams.pos += 32; *p++ = tb; *p++ = id; *p++ = op; *p++ = (u32)old; *p++ = bytes; *p++ = (u32)mem; *p++ = X1; *p++ = X2; __asm__ volatile ("mr %0,1" : "=r"(sp)); WALK *p = 0; mparams.pos += 4; H->used = mparams.pos;'
for (wi,w),(ei,e),(ii,iu),mx in itertools.product(enumerate(W),enumerate(E),enumerate(IU),('m','((mstate)msp)')):
    b=B.replace('IU',iu).replace('LOOP',LOOP).replace('X1','used' if ii else 'foot').replace('X2','foot' if ii else 'used').replace('WALK',w)
    x='static size_t inu2(mstate m) { size_t used; INUSE(m, used) return used; }\nvoid fn_00b9d070(mspace msp, size_t bytes, void* mem, int op, void* old) { mstate m = (mstate)msp; u64 id, tb; u32 sp; size_t used = 0, foot = 0; u32* p; u64* fp; '+e.replace(' U',' '+U).replace('BODY',b)+' }'
    x=re.sub(r'\bH\b','g_0157f5c8_',x).replace('MX',mx)
    V.append(z.replace(o,x)); N.append((wi,ei,ii,mx[:2]))
r=go('00b9d070',V,1500); print([(s,)+N[i] for s,i in r[:14]])
