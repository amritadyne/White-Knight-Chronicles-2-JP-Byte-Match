from qs import *
E={'ptr':('struct C { u32 z[5]; u32 m_20; };\ntypedef C* D;\n','D'),'st':('struct C { u32 z[5]; u32 m_20; };\nstruct D { C* p; };\n','D')}
V=[];N=[]
for k,(d,T) in E.items():
    x='.p' if k=='st' else ''
    for on,o in {'val':'hkBool operator()(%s a, %s b)','ref':'hkBool operator()(const %s& a, const %s& b)','bool':'bool operator()(const %s& a, const %s& b)'}.items():
        V.append(PRE+d+'struct O { inline '+o%(T,T)+' { return a%s->m_20 < b%s->m_20; } };\n'%(x,x)+BD+inst(T,'O')); N.append((k,on))
go('00e045b8',V,N)
