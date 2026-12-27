from dlv import *
import itertools
z=open(S+'/dl_ffi/dl.c').read(); o=fun(z,'fn_00b9d070'); V=[]; N=[]
z=z.replace('struct trace_head { u64 size, unk8, enabled, wrap, used; };','struct trace_head { unsigned long size, unk8, enabled, wrap, used; };')
U='if (sys_lwmutex_unlock(&MX->mutex)) ABORT;'
W=['fp = (u64*)(u32)*(u64*)sp; while (fp != 0) { if (mparams.pos + 8 > H->size) break; mparams.pos += 4; *p++ = (u32)fp[2]; fp = (u64*)(u32)fp[0]; }',
 'fp = (u64*)(u32)*(u64*)sp; while (fp != 0 && mparams.pos + 8 <= H->size) { *p++ = (u32)fp[2]; fp = (u64*)(u32)fp[0]; mparams.pos += 4; }',
 'fp = (u64*)(u32)*(u64*)sp; while (fp != 0) { u64 r; if (mparams.pos + 8 > H->size) break; r = fp[2]; fp = (u64*)(u32)fp[0]; *p++ = r; mparams.pos += 4; }']
ON='static int on(void) { %s }\n'
E=[('','if (H != 0 && g_0157f5cc_ != 0) { if (H->enabled == 0) { out: U return; } if (mparams.pos + 32 >= H->size) { if (H->wrap == 0) goto out; mparams.pos = 0; } BODY } goto out;'),
 (ON%'if (H == 0 || g_0157f5cc_ == 0) return 0; return H->enabled != 0;','if (on()) { if (mparams.pos + 32 >= H->size) { if (H->wrap == 0) goto out; mparams.pos = 0; } BODY } out: U'),
 (ON%'if (H == 0 || g_0157f5cc_ == 0) return 0; if (H->enabled == 0) return 0; if (mparams.pos + 32 >= H->size) { if (H->wrap == 0) return 0; mparams.pos = 0; } return 1;','if (on()) { BODY } U'),
 ('','if (H != 0 && g_0157f5cc_ != 0) { if (H->enabled != 0) { if (mparams.pos + 32 >= H->size) { if (H->wrap == 0) { U return; } mparams.pos = 0; } BODY } } U'),
 ('','do { if (H == 0) break; if (g_0157f5cc_ == 0) break; if (!H->enabled) break; if (mparams.pos + 32 >= H->size) { if (!H->wrap) break; mparams.pos = 0; } BODY } while (0); U')]
LOOP='while (s != 0) { mchunkptr q = align_as_chunk(s->base); while (segment_holds(s, q) && q != m->top && q->head != FENCEPOST_HEAD) { if (!cinuse(q)) foot -= chunksize(q); q = next_chunk(q); } s = s->next; }'
IU=['if (is_initialized(m)) { msegmentptr s = &SG->seg; used = m->footprint; foot = used - (m->topsize + TOP_FOOT_SIZE); LOOP }','if (is_initialized(m)) { foot = inu3((mstate)msp); used = m->footprint; }','foot = inu4((mstate)msp, &used);']
B='__asm__ volatile ("mftb %0" : "=r"(tb)); sys_ppu_thread_get_id(&id); IU p = (u32*)(g_0157f5cc_ + (u32)mparams.pos); mparams.pos += 32; *p++ = tb; *p++ = id; *p++ = op; *p++ = (u32)old; *p++ = bytes; *p++ = (u32)mem; *p++ = used; *p++ = foot; __asm__ volatile ("mr %0,1" : "=r"(sp)); WALK *p = 0; mparams.pos += 4; H->used = mparams.pos;'
inl='static size_t inu3(mstate m) { size_t used; INUSE(m, used) return used; }\nstatic size_t inu4(mstate m, size_t* f) { size_t used = 0; if (is_initialized(m)) { INUSE(m, used) *f = m->footprint; } return used; }\n'
for (wi,w),(ei,(pr,e)),(ii,iu),mx in itertools.product(enumerate(W),enumerate(E),enumerate(IU),('m','((mstate)msp)')):
    b=B.replace('IU',iu).replace('LOOP',LOOP).replace('SG',mx).replace('WALK',w)
    x=inl+pr+'void fn_00b9d070(mspace msp, size_t bytes, void* mem, int op, void* old) { mstate m = (mstate)msp; u64 id, tb; u32 sp; size_t used = 0, foot = 0; u32* p; u64* fp; '+re.sub(r'\bU\b',U,e).replace('BODY',b)+' }'
    x=re.sub(r'\bH\b','g_0157f5c8_',x).replace('MX',mx)
    V.append(z.replace(o,x)); N.append((wi,ei,ii,mx[:2]))
r=go('00b9d070',V,1500); print([(s,)+N[i] for s,i in r[:14]])
