exec(open(__import__('os').environ['S']+'/fam.py').read())
SZ['float']=4
G='if (!M->ok) return 0; if (!M->l.v) return 0; if (!M->l.n) return 0; '
GG_='if (M->ok && M->l.v && M->l.n) { '
T='int x = IV(a++); int y = IV(a++); int z = IV(a); '
R_='Rec* r = &M->l.v[M->l.cur]; '; ST='r->x = x; r->y = y; r->z = z; M->l.cur++; '
ALT=[G+R_+T+ST+'return 1;','int ret = 0; '+GG_+R_+T+ST+'ret = 1; } return ret;',GG_+R_+T+ST+'return 1; } return 0;','Value* v = a; '+G+R_+T.replace('(a','(v')+ST+'return 1;','if (!M->ok) return 0; if (!M->l.ok()) return 0; '+R_+T+ST+'return 1;','if (!M->ready()) return 0; '+R_+T+ST+'return 1;','Li* l = &M->l; if (!M->ok) return 0; if (!l->v) return 0; if (!l->n) return 0; Rec* r = &l->v[l->cur]; '+T+ST+'return 1;','if (!M->ok) return 0; Rec* q = M->l.v; if (!q) return 0; if (!M->l.n) return 0; Rec* r = &q[M->l.cur]; '+T+ST+'return 1;','if (!M->ok) return 0; if (!M->l.v) return 0; if (!M->l.n) return 0; '+T+R_+ST+'return 1;']
for i,b in enumerate(ALT):
 print(i,end=' ')
 go1(0x49912c,'struct Rec { int x, y, z; };\nstruct Li { {{Rec* v; int n; int cur;||union { Rec* v; int q; }; int n; int cur;}} bool ok() { return v && n; } };\nstruct M_ { {{void*||int}} ok; char p[52]; Li l; bool ready() { return ok && l.v && l.n; } };\n',V1,b)
