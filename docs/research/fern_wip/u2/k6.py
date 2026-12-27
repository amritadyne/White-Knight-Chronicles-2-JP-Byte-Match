src=open(__import__('os').environ['S']+'/u2/k5.py').read()
import re
for pp in ('struct Pp { int v[2]; };','struct Pp { union { struct { int a, b; }; int v[2]; }; };','struct Pp { int a, b; Pp& operator=(const Pp& o) { a = o.a; b = o.b; return *this; } };','struct Pp { char c[8]; int g(int i) const { return ((int*)this)[i]; } };','struct Pp { struct { int v[2]; } a; };'):
    s=src.replace('struct Pp { int a, b; };',pp)
    if ' a,' not in pp: s=s.replace('p.a','p.v[0]' if 'int v[2]; };' in pp and '} a' not in pp else '((int*)&p)[0]').replace('p.b','p.v[1]' if 'int v[2]; };' in pp and '} a' not in pp else '((int*)&p)[1]')
    print(pp); s=s.replace("'u32',900","'u32',60").replace("'int',900","'int',60").replace("'void',900","'void',60")
    exec(s)
