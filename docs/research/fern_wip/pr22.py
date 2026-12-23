exec(open('/tmp/claude-0/s/551377546439/scratchpad/pr2.py').read().split('P=iter')[0])
import re
for a in (0x48934c,0x488f24):
    s=rd(a); T={'0':s}
    i=s.index('if (G.c->k)') if 'if (G.c->k)' in s else s.index('if (!G.c->k)'); b=s[i:]; h=s[:i]
    T['g']=h+'Gl* g = &G; '+b.replace('G.c','g->c')
    T['r']=h+'Gl& g = G; '+b.replace('G.c','g.c')
    T['f']=h.replace('extern "C" {\nstatic','static inline C* cur() { return G.c; }\nextern "C" {\nstatic',1)+b.replace('G.c','cur()')
    T['m']=h.replace('C* c; };','C* c; C* get() { return c; } };')+b.replace('G.c','G.get()')
    T['k']=h+'int k; '+b.replace('int k = ','k = ')
    T['k2']=h+'int k; Rec* l; int i; '+b.replace('int k = ','k = ').replace('Rec* l =','l =').replace('int i =','i =')
    T['v']=h+b.replace('int k = ','void* k = (void*)')
    T['b']=h+b.replace('int k = ','bool k = ')
    T['u']=h+b.replace('int k = ','u32 k = ')
    m=re.search(r'int k = [^;]*; Rec\* l = [^;]*; int i = [^;]*;',b)[0]; k_,l_,i_=[x.split(' = ')[1] for x in m.rstrip(';').split('; ')]
    T['in']=h+b.replace(m,f'{k_.join(["int k = ",";"])} {re.search("Rec. l = [^;]*;",b)[0]}').replace('l[i]',f'l[{i_}]')
    T['nl']=h+b.replace(m,f'int k = {k_}; Rec* r = &{l_}[{i_}];').replace(' Rec* r = &l[i];','')
    T['nl2']=h+b.replace(m,f'int k = {k_}; Rec* r = {l_} + {i_};').replace(' Rec* r = &l[i];','')
    T['kst']=T['nl'].replace('int k = ','Rec* k = (Rec*)')
    fam.sv(a,T,3)
