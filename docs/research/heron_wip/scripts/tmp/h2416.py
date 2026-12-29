src=open('/tmp/claude-0/h2415.py').read(); i=src.index("\nif k=='0':"); a=src.index("LS='''"); b=src.index("LP='for")
z0=src[:i]; z1=src[a:b]; exec(z0); exec(z1)
IN='__builtin_memset(&n, 0, 16); @@n '
OKK='@@x.b0 = 1; @@x.k16 = ++g_014146b4;'
sh=['for (int i = 0; i < 128; i++) { if (@@w.k16 == 0) { fn_0013bae4(@@w.sub); N n; IN if (fn_0013ba28(@@w.sub, &n) == 0) { OK return 1; } return 0; } } return 0;',
'int r = 0; for (int i = 0; i < 128; i++) { if (@@w.k16 == 0) { fn_0013bae4(@@w.sub); N n; IN if (fn_0013ba28(@@w.sub, &n) == 0) { OK r = 1; } break; } } return r;',
'int r = 0; bool f = false; for (int i = 0; i < 128 && !f; i++) { if (@@w.k16 == 0) { fn_0013bae4(@@w.sub); N n; IN if (fn_0013ba28(@@w.sub, &n) == 0) { OK r = 1; } f = true; } } return r;',
'int r = 0; for (int i = 0; i < 128; i++) { if (@@w.k16 != 0) continue; fn_0013bae4(@@w.sub); N n; IN if (fn_0013ba28(@@w.sub, &n) != 0) return 0; OK return 1; } return 0;',
'int r = 0; N n; for (int i = 0; i < 128; i++) { if (@@w.k16 == 0) { fn_0013bae4(@@w.sub); IN if (fn_0013ba28(@@w.sub, &n) == 0) { OK r = 1; } i = 128; } } return r;',
'bool f = false; int r = 0; int i = 0; do { if (@@w.k16 == 0) { fn_0013bae4(@@w.sub); N n; IN if (fn_0013ba28(@@w.sub, &n) == 0) { OK r = 1; } f = true; } i++; } while (i < 128 && !f); return r;',
'int r = 0; Gd g; for (int i = 0; i < 128; i++) { if (@@w.k16 == 0) { fn_0013bae4(@@w.sub); N n; IN if (fn_0013ba28(@@w.sub, &n) == 0) { OK r = 1; } break; } } return r;',
'for (int i = 0; i < 128; i++) { Em em; if (@@w.k16 == 0) { fn_0013bae4(@@w.sub); N n; IN if (fn_0013ba28(@@w.sub, &n) == 0) { OK return 1; } return 0; } } return 0;',
'for (int i = 0; i < 128; i++) { if (@@w.k16 == 0) { Em em; fn_0013bae4(@@w.sub); N n; IN if (fn_0013ba28(@@w.sub, &n) == 0) { OK return 1; } return 0; } } return 0;',
'for (int i = 0; i < 128; i++) { if (@@w.k16 == 0) { NZ n; fn_0013bae4(@@w.sub); IN if (fn_0013ba28(@@w.sub, &n) == 0) { OK return 1; } return 0; } } return 0;']
sh=[x.replace('IN',IN).replace('OK',OKK) for x in sh]
W('000f465c',LS+'struct Em { ~Em() {} }; struct NZ : N { ~NZ() {} }; struct Gd { ~Gd() {} };\nextern "C" int fn_@A(S* s, u32 a, u32 b, u32 c) { @@S }',flags='-O2',alts=[('@@S',sh),('@@n',['n.a = b; n.b = c; n.c = 0; n.d = a; n.k16 = s->k20908; n.k20 = s->k20912;','n.d = a; n.c = 0; n.a = b; n.b = c; n.k16 = s->k20908; n.k20 = s->k20912;']),('@@w',['s->e[i]']),('@@x',['s->e[i]','(*(s->e + i))'])],mx=300,show=60)
