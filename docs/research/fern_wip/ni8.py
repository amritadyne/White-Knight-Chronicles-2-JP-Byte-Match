import sys,os,itertools,re
import ni7; from ni7 import *
from alt import alt
z=body(ni7.F['00b8313c'][0][1])
i=z.index('void f(RT* t)'); pre=z[:i]
O={'a':['P3* a = g->a; CK','CK P3* a = g->a;','G* gp = g; CK P3* a = gp->a;','G* gp = g; CKG','P3* a = g->a; CKA','G* gp = g; P3* a = gp->a; CK'],
'sig':['RT* t','RT& t_','const RT* t'],
'cs':['Tg* c0 = t->c[0]; Tg* c1 = t->c[1]; Tg* c2 = t->c[2]; Tg* c3 = t->c[3]; Tg* z = t->z;','Tg* c0 = t->c[0], *c1 = t->c[1], *c2 = t->c[2], *c3 = t->c[3]; Tg* const z = t->z;','Tg* z = t->z; Tg* c0 = t->c[0]; Tg* c1 = t->c[1]; Tg* c2 = t->c[2]; Tg* c3 = t->c[3];','NONE'],
'ini':['Tg* c[4] = {0, 0, 0, 0}; c[0] = c0; c[1] = c1; c[2] = c2; c[3] = c3;','Tg* c[4] = {c0, c1, c2, c3};','Tg* c[4]; c[0] = c0; c[1] = c1; c[2] = c2; c[3] = c3;','Tg* c[4] = {0, 0, 0, 0}; c[3] = c3; c[2] = c2; c[1] = c1; c[0] = c0;'],
'dz':['s.df = 2; s.dp = 64; s.dof = 0; s.dl = 0;','s.df = 2; s.dl = 0; s.dof = 0; s.dp = 64;','s.dl = 0; s.dof = 0; s.dp = 64; s.df = 2;','s.dof = 0; s.dp = 64; s.dl = 0; s.df = 2;','s.dp = 64; s.dof = 0; s.dl = 0; s.df = 2;'],
'zi':['s.df = z->b5; s.dl = z->b20; s.dof = z->w8; s.dp = z->w12;','s.dl = z->b20; s.dof = z->w8; s.dp = z->w12; s.df = z->b5;','s.df = z->b5; s.dof = z->w8; s.dp = z->w12; s.dl = z->b20;','s.dp = z->w12; s.dof = z->w8; s.dl = z->b20; s.df = z->b5;'],
'lp':['for (int i = 0; i < 4; i++) { Tg* p = c[i]; if (p)','for (u32 i = 0; i < 4; i++) { Tg* p = c[i]; if (p)','for (int i = 0; i < 4; i++) { if (c[i])'],
'li':['s.cl[i] = p->b20; s.co[i] = p->w8; s.cp[i] = p->w12;','s.cp[i] = p->w12; s.co[i] = p->w8; s.cl[i] = p->b20;','s.co[i] = p->w8; s.cp[i] = p->w12; s.cl[i] = p->b20;'],
'le':['s.cl[i] = 0; s.co[i] = 0; s.cp[i] = 64;','s.cp[i] = 64; s.co[i] = 0; s.cl[i] = 0;','s.co[i] = 0; s.cp[i] = 64; s.cl[i] = 0;'],
'bs':['Tg* p = c0; if (!p) p = c1; if (p) { s.cf = p->b5; } else { s.cf = 16; p = z; }','Tg* p = c0 ? c0 : c1; if (p) { s.cf = p->b5; } else { s.cf = 16; p = z; }','Tg* p = c0 ? c0 : c1; Tg* b = z; s.cf = 16; if (p) { s.cf = p->b5; b = p; } p = b;','Tg* b = z; Tg* p = c0; if (!p) p = c1; if (p) { b = p; s.cf = p->b5; } else s.cf = 16; p = b;','z = z; Tg* q = c0 ? c0 : c1; if (q) { z = q; s.cf = q->b5; } else s.cf = 16; Tg* p = z;','Tg* q = c0; if (!q) q = c1; if (q) { s.cf = q->b5; z = q; } else { s.cf = 16; } Tg* p = z;'],
'en':['s.type = p->b4; s.aa = p->b21; s.w = p->w16; s.h = p->h18; s.x = 0; s.y = 0;','s.type = p->b4; s.aa = p->b21; s.x = 0; s.y = 0; s.w = p->w16; s.h = p->h18;','s.x = 0; s.y = 0; s.w = p->w16; s.h = p->h18; s.type = p->b4; s.aa = p->b21;','s.w = p->w16; s.h = p->h18; s.x = 0; s.y = 0; s.type = p->b4; s.aa = p->b21;','s.aa = p->b21; s.type = p->b4; s.w = p->w16; s.h = p->h18; s.x = 0; s.y = 0;'],
'st':['ST(a->c, &s);','Ct* k = a->c; ST(k, &s);','{ const SF& r = s; ST(a->c, &r); }'],
'tg':['s.ct = X','u32 ct; ct = X s.ct = ct;'],
'lw':['u32 lw = 31 - __cntlzw(s->w); u32 lh = 31 - __cntlzw(s->h); u32 fm','u32 lh = 31 - __cntlzw(s->h); u32 lw = 31 - __cntlzw(s->w); u32 fm','const u16 w_ = s->w; const u16 h_ = s->h; u32 lw = 31 - __cntlzw(w_); u32 lh = 31 - __cntlzw(h_); u32 fm','u32 w_ = s->w; u32 h_ = s->h; u32 lw = 31 - __cntlzw(w_); u32 lh = 31 - __cntlzw(h_); u32 fm'],
'y':['(s->h - ((s->h & 0x1000) >> 12)) | (1 << 12)','(s->h - ((s->h >> 12) & 1)) | (1 << 12)','(u32)(s->h - ((s->h & 0x1000) >> 12)) | (1 << 12)','((u32)s->h - (((u32)s->h & 0x1000) >> 12)) | (1 << 12)'],
}
TG='if (c0) { s.ct = 1; if (c1) { s.ct = 19; if (c2) { s.ct = 23; if (c3) s.ct = 31; } } } else if (c1) s.ct = 2; else { if (c0 || c1 || c2 || c3) return; s.ct = 0; }'
def build(o):
  p=pre.replace(O['lw'][0],o['lw']).replace(O['y'][0],o['y'])
  ck='if (!(c0 || c1 || c2 || c3 || z)) return;'
  cs=o['cs']; ini=o['ini']
  a=o['a'].replace('CKG',ck+' P3* a = gp->a;').replace('CKA','if (c0 == 0 && c1 == 0 && c2 == 0 && c3 == 0 && z == 0) return;').replace('CK',ck)
  tg=TG if 'ct = X' in o['tg'] and 'u32' not in o['tg'] else 'u32 ct; '+TG.replace('s.ct','ct')+' s.ct = ct;'
  lp=o['lp']; li=o['li']; 
  if 'p = c[i]' not in lp: li=li.replace('p->','c[i]->')
  b='%s %s %s SF s; %s if (z) { %s } %s { %s } else { %s } } %s %s %s %s'%(cs,a,ini,o['dz'],o['zi'],lp,li,o['le'],tg,o['bs'],o['en'],o['st'])
  if cs=='NONE':
    b=b[4:]
    b=re.sub(r'\bc([0-3])\b',r't->c[\1]',b); b=re.sub(r'(?<![\w>.])z\b(?!\s*=\s)','t->z',b)
  if '&' in o['sig']: b='RT* t = &t_; '+b
  return p+'void f(%s) { %s }'%(o['sig'],b)
if __name__=='__main__':
  O['sig']=O['sig'][:1]
  alt('00b8313c','P2RT',build,O,rounds=6,pairs=150)
