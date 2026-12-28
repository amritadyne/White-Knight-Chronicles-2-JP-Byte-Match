from iu2 import *
s=open(S+'/hp/iug.cpp').read(); init('00e7ca30',s)
nsx=re.search(r'if \(!sp\) .*?dst = sp;',s).group(0)
i=s.index('ch.d[wr] = dst; if'); print(s[i-150:i+160])
X=['if (sp) { dst = sp; } else { dst = nk(); }','if (sp) { } else sp = nk(); dst = sp;','dst = sp; if (!dst) dst = nk();','dst = sp ? sp : nk();','{ Ck* q = sp; if (!q) q = nk(); dst = q; }','if (!sp) { TM_* const t = TM; sp = nkt(t); } dst = sp;','if (!sp) { sp = (Ck*)TM->gt(11, 32); sp->m_0 = 0; } dst = sp;','if (!sp) { void* const q = TM->gt(11, 32); sp = (Ck*)q; sp->m_0 = 0; } dst = sp;','if (!sp) { sp = (Ck*)gg(TM->m_28[11], TM); sp->m_0 = 0; } dst = sp;']
s=s.replace('extern "C" void fn_00e7ca30(','static inline Ck* nkt(TM_* t) { Ck* p = (Ck*)t->gt(11, 32); p->m_0 = 0; return p; } static inline void* gg(Rw& w, TM_* t) { Fe* p = w.h; if (p) { w.n--; w.h = p->m_n; return p; } return t->ga(11, 32); }\nextern "C" void fn_00e7ca30(')
C=['ch.d[wr] = dst;','ch[wr] = dst;','{ Ck** const p = ch.d; p[wr] = dst; }','{ Ck** const p = &ch.d[wr]; *p = dst; }','{ Ck*& p = ch[wr]; p = dst; }','(&ch.d[0])[wr] = dst;']
W=['sp = 0; wr++;','wr++; sp = 0;']
J=[(s.replace('ch.d[wr] = dst; if',c+' if').replace(nsx,x).replace('sp = 0; wr++;',w),(a,b,w[:3])) for a,c in enumerate(C) for b,x in enumerate([nsx]+X) for w in W]
ev(J,out='hp/iuh',top=6); raw(open(S+'/hp/iuh.cpp').read(),n=0,m=40)
