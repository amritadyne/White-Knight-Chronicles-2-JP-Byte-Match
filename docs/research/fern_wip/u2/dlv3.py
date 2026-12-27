from dlv import *
import itertools
z=open(S+'/dl_ffi/dl.c').read(); o=fun(z,'fn_00b9d384'); V=[]; N=[]
T='fn_00b9d070(m, 0, (void*)-1, 3, 0);'
IN=['@Bused = m->footprint - (m->topsize + TOP_FOOT_SIZE);','@Bused = m->footprint; used -= m->topsize; used -= TOP_FOOT_SIZE;','size_t mfree = m->topsize + TOP_FOOT_SIZE; @Bused = m->footprint - mfree;','size_t fp = m->footprint; @Bused = fp - (m->topsize + TOP_FOOT_SIZE);']
SG=[('mstate m',''),('void* msp','mstate m = (mstate)msp; ')]
GM=['m == mparams.gm','mparams.gm == m','M == mparams.gm']
LP=['s = &m->seg; while (s != 0) {','for (s = &m->seg; s != 0; s = s->next) {']
for i,(I0,(sg,pr),gm,lp,inl) in enumerate(itertools.product(IN,SG,GM,LP,(0,1,2))):
    if gm[0]=='M': 
        if not pr: continue
        gm='msp == mparams.gm'
    L=lp+' mchunkptr q = align_as_chunk(s->base); while (segment_holds(s, q) && q != m->top && q->head != FENCEPOST_HEAD) { if (!cinuse(q)) used -= chunksize(q); q = next_chunk(q); } '+('s = s->next; } ' if 'while (s' in lp else '} ')
    c=I0.replace('@B','')+' '+L
    fin='if (%s) return used < 16; return used < 512;'%gm
    if inl==0: x='int fn_00b9d384(%s) { %ssize_t used; msegmentptr s; if (PREACTION(m)) return 1; if (!is_initialized(m)) { %s return 1; } { %s } %s %s }'%(sg,pr,T,c,T,fin)
    if inl==1: x='static size_t inu(mstate m) { size_t used = 0; msegmentptr s; if (is_initialized(m)) { %s } return used; }\nint fn_00b9d384(%s) { %ssize_t used; if (PREACTION(m)) return 1; used = inu(m); %s %s }'%(c,sg,pr,T,fin)
    if inl==2: x='static size_t inu(mstate m) { size_t used = 0; msegmentptr s; if (is_initialized(m)) { %s } return used; }\nint fn_00b9d384(%s) { %ssize_t used; if (PREACTION(m)) return 1; if (!is_initialized(m)) { %s return 1; } used = inu(m); %s %s }'%(c,sg,pr,T,T,fin)
    V.append(z.replace(o,x)); N.append((I0[:30],sg,gm,lp[:5],inl))
r=go('00b9d384',V,1200); print([N[i] for _,i in r[:6]])
