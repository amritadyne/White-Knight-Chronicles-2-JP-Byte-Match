from iu2 import *
s=open(S+'/hp/iuh.cpp').read(); init('00e7ca30',s)
nsx=re.search(r'if \(!sp\) .*?dst = sp;',s).group(0)
A='if (!sp) { sp = (Ck*)TM->gt(11, 32); sp->m_0 = 0; } dst = sp;'
b=s.replace(nsx,A); raw(b,n=1,m=30)
s=s.replace('extern "C" void fn_00e7ca30(','static inline void z0(Ck* c) { c->m_0 = 0; } static inline void nk2(Ck*& q) { q = (Ck*)TM->gt(11, 32); q->m_0 = 0; } static inline void nk3(Ck** q) { Ck* p = (Ck*)TM->gt(11, 32); *q = p; p->m_0 = 0; } static inline Ck* gk() { return (Ck*)TM->gt(11, 32); }\nextern "C" void fn_00e7ca30(')
X=['if (!sp) { nk2(sp); } dst = sp;','if (!sp) { nk3(&sp); } dst = sp;','if (!sp) { sp = gk(); z0(sp); } dst = sp;','if (!sp) { sp = gk(); int* p = (int*)sp; *p = 0; } dst = sp;','if (!sp) { Ck* q = gk(); sp = q; q->m_0 = 0; } dst = sp;','if (!sp) { void* q = gk(); ((Ck*)q)->m_0 = 0; sp = (Ck*)q; } dst = sp;','if (!sp) { Ck* q = gk(); q->m_0 = 0; sp = q; } dst = sp;','if (!sp) { sp = gk(); *(int*)sp = 0; } dst = sp;','if (!sp) { int* q = (int*)gk(); sp = (Ck*)q; *q = 0; } dst = sp;']
hd=s[s.index('  Ck* src = '):s.index('  for (;;)')]
J=[(s.replace(nsx,x),i) for i,x in enumerate(X)]
J+=[(s.replace(nsx,x).replace(hd,hd.replace('Ck* dst = new Ck;','Ck* dst = gk(); dst->m_0 = 0;').replace('Ck* dst = nk();','Ck* dst = gk(); dst->m_0 = 0;')),(i,'h')) for i,x in enumerate(X)]
J+=[(s.replace(nsx,x).replace(hd,hd.replace('Ck* dst = new Ck;','Ck* dst; nk2(dst);').replace('Ck* dst = nk();','Ck* dst; nk2(dst);')),(i,'h2')) for i,x in enumerate(X)]
ev(J,out='hp/iui',top=6); raw(open(S+'/hp/iui.cpp').read(),n=0,m=40)
