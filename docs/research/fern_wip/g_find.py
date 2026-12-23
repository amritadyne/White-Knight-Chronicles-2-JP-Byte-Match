def gen(R):
    import re
    at=R(['(&list[X])','(list + X)','((E*)((u32)list + (X) * 16))','((E*)((X) * 16 + (u32)list))','((E*)((char*)list + (X) * 16))','at(X)','atu(X)','ati(X)','(&rf(X))','(&(*this)[X])','((E*)(list_u + (X) * 16))','((E*)((X) * 16 + list_u))'])
    dat=R([at,at,'(&list[X])','at(X)'])
    bn=R(['int','u32','int','s16']); 
    eq=R(['A->key == k','k == A->key','A->is(k)','A->getKey() == k','k == A->getKey()'])
    ret=R(['E*','E*','E&','u32','int']); 
    rv={'E*':'%s','E&':'*%s','u32':'(u32)%s','int':'(int)%s'}[ret]
    st=R(['if (EQ) return RV; ','E* e = A; if (EQe) return RVe; ','E& r = *A; if (EQr) return RVr; ','if (!(EQ)) continue; return RV; ','E* e = A; if (EQe) { res = e; break; } ','if (EQ) { res = A; break; } ','if (EQ) { j = i; break; } ','E* e = A; if (!(EQe)) continue; return RVe; ','int kk = A->key; if (kk == k) return RV; ','if (EQ) { return RV; } '])
    n=R(['n','n','cnt','size()'])
    lp=R(['for (B i = 0; i < N; i++) { S}','B i = 0; while (i < N) { S i++; }','B i; for (i = 0; i < N; ++i) { S}','for (B i = 0; i != N; i++) { S}','if (N > 0) { B i = 0; do { S i++; } while (i < N); }'])
    s=st.replace('EQe',eq.replace('A','e')).replace('EQr',eq.replace('A->','r.')).replace('EQ',eq.replace('A',at.replace('X','i'))).replace('RVe',rv%'e').replace('RVr',rv%'(&r)').replace('RV',rv%at.replace('X','i')).replace('= A','= '+at.replace('X','i')).replace('*A','*'+at.replace('X','i')).replace('A->',at.replace('X','i')+'->')
    if 'while' in lp: s=s.replace('continue;','{ i++; continue; }')
    body=lp.replace('S}',s+'}').replace('S i++',s+' i++').replace('B',bn).replace('N',n)
    d=dat.replace('X','def')
    if 'res =' in s: body='E* res = 0; '+body+' '+R(['if (!res) res = %s; return %s;'%(d,rv%'res')]*2)
    elif 'j = i' in s: body='int j = def; '+body+' return '+rv%dat.replace('X','j')+';'
    else: body+=' return '+rv%d+';'
    if 'list_u' in body: body='u32 list_u = (u32)list; '+body
    if n=='cnt': body='int cnt = n; '+body
    loc=R([0,0,1])
    kt=R(['int k','int k','const int& k','u32 k'])
    cls=R(['','','index'])
    use=R(['F e = CALL; return e->tab[e->idx].v;','return CALL->cur()->v;','return CALL->cur2().v;','R* r = CALL->cur(); return r->v;','return cur()->v;'])
    e2='((E*)&g.find(ARG))' if ret=='E&' else '((E*)g.find(ARG))' 
    arg=R(['fn_00aacba8()','key']); pre='int key = fn_00aacba8(); ' if arg=='key' else ''
    use=use.replace('F e','E* e').replace('CALL',e2.replace('ARG',arg))
    curf='static inline R* cur() { E* e = %s; return &e->tab[e->idx]; }\n'%e2.replace('ARG','fn_00aacba8()') 
    if use.startswith('return cur()'): pre=''
    if loc and 'list_u' not in body: body='E* p = list; '+re.sub(r'\blist\b','p',body)
    gl=R(['extern S g;','extern S g;']); et=R(['int','u32'])
    pads=R(range(3))
    return ('#include "wkc2.h"\n'+''.join(f'extern int pad_{i};\n' for i in range(pads))+'struct R { char p[4]; int v; char q[308]; }; struct E { '+et+' key; R* tab; u32 x; int idx; inline R* cur() { return &tab[idx]; } inline R& cur2() { return tab[idx]; } inline bool is(int k) const { return key == k; } inline int getKey() const { return key; } };\nstruct S { u32 z; E* list; int n; int def; inline int size() const { return n; } inline E* at(int i) { return &list[i]; } inline E* atu(u32 i) { return &list[i]; } inline E* ati(int i) { return (E*)((int)list + i * 16); } inline E& rf(int i) { return list[i]; } inline E& operator[](int i) { return list[i]; } inline '+ret+' find('+kt+') { '+body+' } };\n'+gl+'\nextern "C" int fn_00aacba8();\n'+curf+'extern "C" int fn_00aa9e88() { '+pre+use+' }\n')
