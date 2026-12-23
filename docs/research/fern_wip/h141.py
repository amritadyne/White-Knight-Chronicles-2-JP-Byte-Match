exec(open(__import__('os').environ['S']+'/h138.py').read().split('# 437914')[0])
import re
src=open('build/try/ke/00439a90.cpp').read(); i=src.index('int fn_00439a90('); H=src[:i]
T={}
F='struct HH { int x[4]; inline int get(void* s) { return fn_000769b4(this, s, 0, -1, 0, 0); } };'
CALL=['fn_000769b4(&H_, SRC, 0, -1, 0, 0)','id_of(SRC)','id_at(ARG)']
H2=H.replace('static __attribute__','static inline int id_of(void* s) { return fn_000769b4(&H_, s, 0, -1, 0, 0); }\nstatic inline int id_at(Value* v) { return fn_000769b4(&H_, fn_00041bd0(v), 0, -1, 0, 0); }\nstatic __attribute__',1)
LP=['for (int i = 0; i < 17; i++) { if (i >= n) break; e->name[i] = C; }','for (int i = 0; i < 17; i++) { if (i == n) break; e->name[i] = C; }','for (int i = 0; i < 17 && i < n; i++) e->name[i] = C;','for (int i = 0; i < n && i < 17; i++) e->name[i] = C;','for (int i = 0; i < n; i++) { if (i >= 17) break; e->name[i] = C; }','for (int i = 0; i < 17; i++) { if (n <= i) break; e->name[i] = C; }','for (int i = 0; i < 17; i++) { if (i >= n) return 1; e->name[i] = C; }']
W2=['T* t = M; if (!stub_00436534(t, -1)) return 0; E* e = &t->list[t->cur]; LP return 1; }','T* t = M; int r = 0; if (stub_00436534(t, -1)) { E* e = &t->list[t->cur]; LP r = 1; } return r; }','T* t = M; bool r = false; if (stub_00436534(t, -1)) { E* e = &t->list[t->cur]; LP r = true; } return r; }','T* t = M; if (!stub_00436534(t, -1)) return 0; E* e = &t->list[t->cur]; int c = n; LP2 return 1; }','T* t = M; if (stub_00436534(t, -1)) { E* e = &t->list[t->cur]; LP return 1; } return 0; }']
for (a,c),(b,l),(d,w),(s,sr),nt,p in itertools.product(enumerate(CALL),enumerate(LP),enumerate(W2),enumerate(('a++','&a[i]','a+@')),('int n','u32 n'),(0,3)):
    q=sr; l2=l
    if sr=='a+@': q='a'; l2=l.replace('= C;','= C; a++;'); l2=l2 if '{' in l2 else re.sub(r'(e->name.*)$',r'{ \1 }',l2)
    l2=l2.replace('C;',c.replace('SRC',f'fn_00041bd0({q})').replace('ARG',q)+';',1)
    x=w.replace('LP2',re.sub(r'\bn\b','c',l2)).replace('LP',l2)
    T[f'{a}{b}{d}{s}{nt[0]}{p}']=''.join(f'extern int pd_{z};\n' for z in range(p)).join(['','']) + H2.replace('extern T*',''.join(f'extern int pd_{z};\n' for z in range(p))+'extern T*',1)+f'int fn_00439a90(Value* a, {nt}) {{ '+x+' }\n'
sv(0x439a90,T,3)
