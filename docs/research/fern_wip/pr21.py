exec(open('/tmp/claude-0/s/551377546439/scratchpad/pr2.py').read().split('P=iter')[0])
import re
for a in (0x48934c,0x488f24):
    s=rd(a); T={'0':s}
    i=s.index('if (!G.c->k) {'); L=s[i:]
    s1=re.search(r'Rec\* l = [^;]*;',L)[0]
    body=L[L.index('if (k) { ')+9:L.index('return 1; }')]
    for cn,c in (('G','G.c'),('c','c')):
        pre='' if cn=='G' else 'C* c = G.c; '
        q=lambda t:t.replace('G.c',c)
        base='int k = stub_00487988(G.c); '+s1+' int i = stub_004879c8(G.c); '
        T[cn+'a']=s[:i]+pre+q('if (G.c->k) return 0; '+base+'if (!stub_00487454(G.c)) return 0; Rec* r = &l[i]; if (!r) return 0; if (!k) return 0; '+body+'return 1;')+'\n}\n}\n'
        T[cn+'b']=s[:i]+pre+q('if (G.c->k) return 0; '+base+'if (!stub_00487454(G.c)) return 0; Rec* r = &l[i]; if (r and k) { '+body+'return 1; } return 0;')+'\n}\n}\n'
        T[cn+'c']=s[:i]+pre+q('if (G.c->k) return 0; '+base+'{ if (stub_00487454(G.c)) { Rec* r = &l[i]; if (!r) return 0; if (k) { '+body+'return 1; } } return 0; }')+'\n}\n}\n'
    T2={}
    for k,t in T.items():
        T2[k]=t; T2[k+'o']=re.sub(r'(int k = [^;]*;)','',t).replace('if (!k)','if (!k)') if 0 else t.replace('int b, k;','int b, k;')
        T2[k+'u']=t.replace('u8 k; }','bool k; }')
    fam.sv(a,T2,3)
