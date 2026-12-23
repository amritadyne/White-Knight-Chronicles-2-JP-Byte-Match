import hdr; from hdr import *
x=open('build/try/ke/e7.cpp').read(); a=0xe609b4
def sco(tag,y):
    open('build/try/ke/z_'+tag.replace(' ','').replace('.','')+'.cpp','w').write(y); t={tag:y}; r=compile_texts(t,{tag:P.flags_at(a)}); q=r[tag]
    if isinstance(q,str) or q is None: print(tag,'ERR',(q or '')[-300:]); return
    ob=Object(q)
    for n,sec,st,sz in ob.functions():
        if n=='.fn_00e609b4':
            s=R_.score(ob.section_bytes(sec)[st:st+sz],o.read(a,F[a]),reloc_masks(ob,sec,st,sz)); print(tag,sz,0 if s[2] else s[0])
import re
sco('base',x)
def sub(y,l2):   # l.f_60.. to matrix t
    y=y.replace('FIELD(vec, (char*)(&l.f_60) + 16, 0)',l2[1]).replace('FIELD(vec, (char*)(&l.f_60) + 32, 0)',l2[2]).replace('(&l)->f_70',l2[1]).replace('(&l)->f_80',l2[2]).replace('(&l)->f_60',l2[0])
    return y.replace('_l l;','_l l; hk_mat3 t;')
sco('t.c',sub(x,['t.c0.v','t.c1.v','t.c2.v']))
sco('t.ix',sub(x,['(&t.c0)[0].v','(&t.c0)[1].v','(&t.c0)[2].v']))
sco('t.col',sub(x,['t.c0.v','(&t.c0)[1].v','(&t.c0)[2].v']))
def rr(y,l2): return y.replace('(&l)->f_30',l2[0]).replace('(&l)->f_40',l2[1]).replace('(&l)->f_50',l2[2]).replace('_l l;','_l l; hk_mat3 r;')
sco('r.c',rr(x,['r.c0.v','r.c1.v','r.c2.v']))
sco('r.ix',rr(x,['(&r.c0)[0].v','(&r.c0)[1].v','(&r.c0)[2].v']))
z=rr(sub(x,['t.c0.v','(&t.c0)[1].v','(&t.c0)[2].v']),['r.c0.v','r.c1.v','r.c2.v']); sco('both',z)
z=rr(sub(x,['t.c0.v','(&t.c0)[1].v','(&t.c0)[2].v']),['(&r.c0)[0].v','(&r.c0)[1].v','(&r.c0)[2].v']); sco('both.ix',z)
z=re.sub(r'a1->f_0','((const hk_mat3*)a1)->col(0).v',x); z=z.replace('a1->f_10','((const hk_mat3*)a1)->col(1).v').replace('a1->f_20','((const hk_mat3*)a1)->col(2).v'); sco('a1col',z)
print('----')
def subT(y,d):
    y=y.replace('FIELD(vec, (char*)(&l.f_60) + 16, 0)','FIELD(vec, (char*)(&t.a) + 16, 0)').replace('FIELD(vec, (char*)(&l.f_60) + 32, 0)','FIELD(vec, (char*)(&t.a) + 32, 0)').replace('(&l)->f_70','(&t)->b').replace('(&l)->f_80','(&t)->c').replace('(&l)->f_60','(&t)->a')
    i=y.index('void fn_00e609b4'); y=y[:i]+d+y[i:]
    return y.replace('_l l;','_l l; TT t;')
sco('T vec',subT(x,'struct TT { vec a, b, c; };\n'))
sco('T vf4',subT(x,'struct TT { vf4 a, b, c; };\n'))
sco('T pad',subT(x,'struct TT { vec a, b, c; char p[16]; };\n'))
sco('T pre',subT(x,'struct TT { char p[16]; vec a, b, c; };\n'))
w=x.replace('(&l)->f_70','FIELD(vec, (char*)(&l.f_60) + 16, 0)').replace('(&l)->f_80','FIELD(vec, (char*)(&l.f_60) + 32, 0)'); sco('l idx',w)
sco('T vec idx',subT(w,'struct TT { vec a, b, c; };\n'))
