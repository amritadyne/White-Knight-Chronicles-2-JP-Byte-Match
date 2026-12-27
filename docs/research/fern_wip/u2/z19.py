exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
t=open(S+'/u2/z13.py').read(); exec(t[t.index("ND='''"):t.index("O=[]\nkf")])
ND2=ND.replace('s8 m_54;','char m_54;')
O=[]
def ko(b): return 'static inline void ko(Vc* v) { %s }\n'%b
BK=['for (int i = 0; i < v->m_54; i++) { X }','for (int i = 0; i < v->m_54; i++) { s16* c = &v->m_56[i]; Y }','s16* c = v->m_56; for (int i = 0; i < v->m_54; i++, c++) { Y }']
def sub(b,cond):
 X='if (v->m_56[i] >= 0) { %sfn_00a8e368(v->m_56[i], 3, 0, 0); fn_00a88434(v->m_56[i]); v->m_56[i] = -1; }'%cond.replace('#','v->m_56[i]')
 Y='if (*c >= 0) { %sfn_00a8e368(*c, 3, 0, 0); fn_00a88434(*c); *c = -1; }'%cond.replace('#','*c')
 return b.replace('X',X).replace('Y',Y)
for nd in (ND,ND.replace('s8 m_54;','volatile s8 m_54;'),ND.replace('s8 m_54;','volatile u8 m_54;'),ND.replace('s8 m_54;','volatile char m_54;')):
 for b in BK:
  for cond in ('if (k || # != h) ','if (!(!k && # == h)) '):
   for l2 in ('for (Vc* w = nxt<Vc>(&v->m_16->m_24); w; w = nxt<Vc>(w)) if (w != v && w->m_8 == v->m_8) ko(w);',):
    O.append((nd+ko(sub(b,'')),sub(b,cond)+' '+l2))
    O.append((nd.replace('s16 m_56[27]','volatile s16 m_56[27]')+ko(sub(b,'').replace('s16* c','volatile s16* c')),sub(b,cond).replace('s16* c','volatile s16* c')+' '+l2))

O=[(h,'Vc* v = (Vc*)v_; '+b) for h,b in O]+[(h,'Vc* v = (Vc*)v_; '+b.replace('w != v','(int)w != v_')) for h,b in O]
G('00a85fa8','int h, int v_, int k','iii',O,w=900)
G('00a85fa8','int h, void* v_, int k','iPvi',O[:len(O)//2],w=900)
