exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
t=open(S+'/u2/z40.py').read(); exec(t[t.index("LS='struct"):t.index("f=open")])
IHN=''.join(x.replace(' in(',' in%d('%i) for i,x in enumerate(IH))
IHN+='static inline void in3(Hd* h) { h->m_12 = 0; h->m_8 = -1; h->l.p = h->l.n = &h->l; }\nstatic inline void in4(Hd* h) { h->l.p = &h->l; h->l.n = &h->l; h->m_8 = -1; h->m_12 = 0; }\nstatic inline void in5(Hd* h) { Ls* l = &h->l; l->n = l; l->p = l; h->m_8 = -1; h->m_12 = 0; }\n'
AL={'a':'G.B = fn_00aa6780(G.N * Z, 1); if (!G.B) goto e; ','b':'{ char* p = fn_00aa6780(G.N * Z, 1); G.B = p; if (!p) goto e; } ','c':'G.B = (Bt*)fn_00aa6780(G.N * Z, 1); if (!G.B) goto e; '}
def al(k,B,N,Z): return AL[k].replace('B',B,1).replace('G.B','G.'+B).replace('.N','.'+N).replace('Z',str(Z))
def al(k,B,N,Z): return AL[k].replace('G.B','G.'+B).replace('G.N','G.'+N).replace('* Z','* %d'%Z)
O=[]
H='struct Gq { int m_0; Hd m_4; Hd m_20; char* m_36; int m_40; Hd m_44; char* m_60; int m_64; int m_68; }; Gq g_01538acc_ = {1};\n'
HV=H.replace('char* m_36','Bt* m_36').replace('char* m_60','Bt* m_60')
for i in range(6):
 for j in range(6):
  for k in range(3):
   for a in 'ac':
    for od in (0,1):
     x='in%d(&G.m_20); '%i; y='in%d(&G.m_4); '%j
     b='fn_00bc80a0(&G, 0, 72); fn_00aa5bb0((void*)c, "sgx-seq-nslot", &G.m_40, 128); fn_00aa5bb0((void*)c, "sgx-seq-nunit", &G.m_64, 128); '+al(a,'m_36','m_40',48)+(x+y if od else y+x)+'fn_00aa4abc(&G.m_20, (char*)G.m_36, G.m_40, 48); '+al(a,'m_60','m_64',140)+'in%d(&G.m_44); fn_00aa4abc(&G.m_44, (char*)G.m_60, G.m_64, 140); G.m_0 = 1; return 1; e: if (G.m_60) fn_00aa47f0(G.m_60); if (G.m_36) fn_00aa47f0(G.m_36); return 0;'%k
     O.append(('struct Bt { int a, b; };\n'+LS%'void*'+IHN+(H if a!='c' else HV),b.replace('G.','g_01538acc_.').replace('&G,','&g_01538acc_,')))
G('00a9b854','int c','i',O,'int',w=1300)
O2=[(h.replace('char* fn_00aa6780','void* fn_00aa6780'),b.replace('= fn_00aa6780','= (char*)fn_00aa6780')) for h,b in O if '(Bt*)' not in b][:80]
O2+=[(h.replace('char* fn_00aa6780','Bt* fn_00aa6780'),b) for h,b in O if '(Bt*)' in b][:80]
O2+=[(h.replace('char*, int, int);','Bt*, int, int);').replace('char* fn_00aa6780','Bt* fn_00aa6780'),b.replace('(char*)','')) for h,b in O if '(Bt*)' in b][:80]
O2+=[(h.replace('char* fn_00aa6780','u32 fn_00aa6780'),b.replace('= fn_00aa6780','= (char*)fn_00aa6780')) for h,b in O if '(Bt*)' not in b][:40]
G('00a9b854','int c','i',O2,'int',w=1300)
