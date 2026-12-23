exec(open(__import__('os').environ['S']+'/fam.py').read())
def st(a,sig,r='int'): return f'static __attribute__((ATT)) {r} stub_{a}({sig}) {{ asm(""); return ({r})1; }}\n'
R=lambda n,k='Rec':f'struct {k} {{ char b[{n}]; }};\n'
G='if (!M->heap) return 0; void* h = fn_0037a39c(M->heap, 0); if (!h) return 0; '

solve(0x453200,R(12)+'enum State { STATE_LIST = 29 };\nstruct M_ { State state; void* heap; char p[84]; Rec* list; int n; int cur; };\n','bool fn_00453200(Value* a)',G+'NT n = fn_00041b4c(a); u32 s = n * sizeof(Rec); M->list = (Rec*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(M->list, 0, s); M->n = n; M->cur = 0; M->state = STATE_LIST;',top=1)
