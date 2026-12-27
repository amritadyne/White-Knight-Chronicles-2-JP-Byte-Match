from dlv import *
import itertools
z=open(S+'/dl_ffi/dl.c').read(); o=fun(z,'fn_00b9d070'); V=[]; N=[]
U='if (sys_lwmutex_unlock(&m->mutex)) ABORT;'
W=['fp = *(u64**)(u32)sp; while (fp != 0) { if (mparams.pos + 8 > H->size) break; mparams.pos += 4; *p++ = fp[2]; fp = (u64*)fp[0]; }',
 'fp = *(u64**)(u32)sp; while (fp != 0) { if (mparams.pos + 8 > H->size) break; *p++ = fp[2]; fp = (u64*)fp[0]; mparams.pos += 4; }',
 'fp = (u64*)(u32)*(u64*)(u32)sp; while (fp != 0 && mparams.pos + 8 <= H->size) { mparams.pos += 4; *p++ = (u32)fp[2]; fp = (u64*)(u32)fp[0]; }',
 'fp = (u64*)(u32)*(u64*)(u32)sp; while (fp != 0) { mparams.pos += 4; if (mparams.pos + 4 > H->size) { mparams.pos -= 4; break; } *p++ = (u32)fp[2]; fp = (u64*)(u32)fp[0]; }',
 'for (fp = (u64*)(u32)*(u64*)(u32)sp; fp != 0; fp = (u64*)(u32)fp[0]) { if (mparams.pos + 8 > H->size) break; *p++ = (u32)fp[2]; mparams.pos += 4; }']
E=['if (H == 0 || g_0157f5cc_ == 0 || H->enabled == 0) { U return; } if (mparams.pos + 32 >= H->size) { if (H->wrap == 0) { U return; } mparams.pos = 0; } BODY U',
 'if (H == 0 || g_0157f5cc_ == 0) goto out; if (H->enabled == 0) goto out; if (mparams.pos + 32 >= H->size) { if (H->wrap == 0) goto out; mparams.pos = 0; } BODY out: U',
 'if (H == 0 || g_0157f5cc_ == 0 || H->enabled == 0) { out: U return; } if (mparams.pos + 32 >= H->size) { if (H->wrap == 0) goto out; mparams.pos = 0; } BODY goto out;']
B='__asm__ volatile ("mftb %0" : "=r"(tb)); sys_ppu_thread_get_id(&id); if (is_initialized(m)) { INUSE(m, used) foot = m->footprint; } p = (u32*)(g_0157f5cc_ + (u32)mparams.pos); mparams.pos += 32; *p++ = tb; *p++ = id; *p++ = op; *p++ = (u32)old; *p++ = bytes; *p++ = (u32)mem; *p++ = foot; *p++ = used; __asm__ volatile ("mr %0,1" : "=r"(sp)); WALK *p = 0; mparams.pos += 4; H->used = mparams.pos;'
B2=B.replace('p = (u32*)(g','p = (u32*)(g').replace(' mparams.pos += 32; *p++ = tb;',' *p++ = tb;').replace('*p++ = used;','*p++ = used; mparams.pos += 32;')
for (wi,w),(ei,e),(bi,b) in itertools.product(enumerate(W),enumerate(E),enumerate((B,B2))):
    x='void fn_00b9d070(mspace msp, size_t bytes, void* mem, int op, void* old) { mstate m = (mstate)msp; u64 id, tb; u32 sp; size_t used = 0, foot = 0; u32* p; u64* fp; '+e.replace('BODY',b.replace('WALK',w)).replace('U ',U+' ').replace(' U',' '+U)+' }'
    x=re.sub(r'\bH\b','g_0157f5c8_',x); 
    if x.endswith(' U }'): x=x[:-4]+' '+U+' }'
    V.append(z.replace(o,x)); N.append((wi,ei,bi))
r=go('00b9d070',V,1800); print([N[i] for _,i in r[:12]])
