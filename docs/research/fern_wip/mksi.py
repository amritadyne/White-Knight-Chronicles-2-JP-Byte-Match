import os,re;S=os.environ['S'];s=open(S+'/si0.cpp').read();d0=eval(open(S+'/ol6_00bd041c.cpp.ax').read())
d={}
i=s.index('extern "C" int fn_00bd2178')
def fn(par,cv,g,body): return 'extern "C" int fn_00bd2178(%s, kitem* x)\n{%s\n    %s\n    key k = x->k;\n    if (!fn_0007d608(&k)) return 0;\n%s\n}\n'%(par,cv,g,body)
C='fn_0007d664(&k, &(const key&)key(cur->k)) < 0'
CU='    kitem* cur = l->first;\n    '
B=[x%C for x in (CU+'if (cur == 0) return l->addfirst(x);\n    if (%s) return l->addfirst(x);\n    cur = place(l, cur, k);\n    return l->after2(cur, x);',
CU+'if (cur == 0 || %s) return l->addfirst(x);\n    cur = place(l, cur, k);\n    return l->after2(cur, x);',
CU+'if (cur == 0) return l->addfirst(x);\n    if (%s) return l->addfirst(x);\n    return l->after2(place(l, cur, k), x);',
CU+'if (cur != 0) {\n        if (%s) return l->addfirst(x);\n        return l->after2(place(l, cur, k), x);\n    }\n    return l->addfirst(x);',
CU+'if (cur != 0) {\n        if (%s) return l->addfirst(x);\n        cur = place(l, cur, k);\n    if (l->after2(cur, x)) return 1; return 0; }\n    return l->addfirst(x);',
CU+'if (cur == 0) return l->addfirst(x);\n    if (%s) return l->addfirst(x);\n    cur = place(l, cur, k);\n    return l->ins(cur, x);',
CU+'if (cur != 0) { if (%s) cur = 0; else cur = place(l, cur, k); }\n    return l->ins(cur, x);')]+['    return l->ins(place2(l, k), x);']
G=['if (!l->canadd(x)) return 0;','if (x == 0 || x->owner == l) return 0;','if (x == 0 || l->hasc(x)) return 0;','if (!l->canb(x)) return 0;','if (x == 0) return 0; if (l->hasc(x)) return 0;']
fs=[fn(p,c,g,b) for p,c in (('L* l',''),('D* d',' L* l = (L*)d;'),('L* m',' L* l = m;')) for g in G for b in B]
p2='''static inline kitem* place2(const L* l, const key& k)
{
    kitem* cur = l->first;
    if (cur == 0) return 0;
    if (fn_0007d664(&k, &(const key&)key(cur->k)) < 0) return 0;
    return place(l, cur, k);
}
struct D { void* v; };
'''
s=s[:i]+p2+fs[0]; d['fn']=fs
ins='    int ins(T* p, T* x) { if (p == 0) return addfirst(x); return after2(p, x); }\n'
k=s.index('    void remove('); s=s[:k]+ins+s[k:]
d['ins']=[ins]+[ins.replace('if (p == 0)',y+' if (p == 0)') for y in ('if (!canadd(x)) return 0;','if (!canb(x)) return 0;')]+['    int ins(T* p, T* x) { if (p != 0) return after2(p, x); return addfirst(x); }\n','    int ins(T* p, T* x) { if (!canadd(x)) return 0; if (p == 0) return addfirst(x); if (!hasd(p)) return 0; return after2(p, x); }\n']
def cur(name):
    i=s.index(name); return s[i:s.index('\n',i)]
for k,nm in (('hb','hasb'),('hc','hasc'),('hd','hasd')):
    c=cur('bool %s(T* n)'%nm); d[k]=[c]+[y for y in d0[k] if y!=c]
c=cur('bool canadd(T* x)'); d['ca']=[c]+[y for y in d0['ca'] if y!=c]
a=s.index('bool after2(T* c'); l=s[a:s.index('x->owner = this;',a)]; d['bt']=[l]+['bool after2(T* c, T* x)\n    {\n        '+y+'\n        ' for y in d0['bt'][:-1]]
a=s.index('    bool before('); l=s[a:s.index('return false;',a)+13]; d['bb']=[l]+['    bool before(T* c, T* x)\n    {\n        '+y for y in d0['bt'][:-1]]
a=s.index('    int addfirst(T*'); l=s[a:s.index('\n        check();',a)]; d['af']=[l]+['    int addfirst(T* x)\n    {\n'+x for x in d0['af']]
d['cc']=['if (c >= 0) cur = p;','if (c < 0) ; else cur = p;']
d['pc']=['static inline kitem* place(const L* l,','static inline kitem* place(L* l,']
d['pc2']=['static inline kitem* place2(const L* l,','static inline kitem* place2(L* l,']
for k in d: assert d[k][0] in s,k
open(S+'/si1.cpp','w').write(s);open(S+'/si1.cpp.ax','w').write(repr(d)); print(len(fs))
