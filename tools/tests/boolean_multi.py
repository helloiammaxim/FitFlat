import asyncio, json, sys
from h import *
# Boolean with several pieces at once: one main shape and two details, in one go and step by step.
# CONFIG = (main kind, main mirrored, details mirrored ['T','F','mix'], layout ['apart','overlap','split'])
KINDS = [('patch', True), ('patch', False), ('cross', True), ('wrap', None)]
CONFIGS = [(k, am, bm, lay) for k, am in KINDS for bm in ['T', 'F', 'mix'] for lay in ['apart', 'overlap']]
CONFIGS += [(k, am, 'T', 'split') for k, am in KINDS[:3]] + [(k, am, 'F', 'split') for k, am in KINDS[:3]]
sel = [int(x) for x in sys.argv[1].split(',')]; CONFIGS = [CONFIGS[i] for i in sel]

# area per side of the sheet pieces of the given decals (holes taken out); a joined piece counts half on each side
AREA = r"""((ids)=>{ const pl=mirrorPlane(); const sd=r=>Math.sign(r.samples.reduce((t,q)=>t+q.point[pl.k]-pl.c,0))>0?1:0;
  const ra=r=>{ let t=0; for(let i=0;i<r.length;i++){const p=r[i],q=r[(i+1)%r.length]; t+=p[0]*q[1]-q[0]*p[1];} return Math.abs(t/2); };
  const a=[0,0]; let n=0; const errs=[];
  for (const d of S.decals) if (ids(d) && d.res && d.res.error) errs.push(d.name+': '+d.res.error);
  for (const p of solvedPieces()) { const d=p.decal; if (!d || d.partOf || !ids(d)) continue; n++; const ar = ra(p.poly) - (p.holes||[]).reduce((t,h)=>t+ra(h),0);
    if (d.mergedMap) { a[0]+=ar/2; a[1]+=ar/2; continue; } const r = p.id[0]==='m' ? d.twin && d.twin.res : d.res; if (r) a[sd(r)]+=ar; }
  return JSON.stringify({a:a.map(Math.round), n, errs}); })"""
async def area_of(pg, test): return json.loads(await ev(pg, f"{AREA}({test})"))
async def wait_done(pg):
    for i in range(400):
        await pg.wait_for_timeout(250)
        if i > 4 and await ev(pg, "S.decals.every(d=>d.res) && !S.busy && !document.querySelector('dialog[open]') ? 1 : 0"): break
    await pg.wait_for_timeout(500)
async def op(pg, o, a, bs):
    """run one Boolean; returns (area per side of what it made, pieces, hint)"""
    n0 = await ev(pg, "S.nextId")
    await ev(pg, f"(()=>{{ const by=n=>S.decals.find(d=>d.name===n && !d.holeOf && !d.partOf); runBoolean('{o}', by({json.dumps(a)}), {json.dumps(bs)}.map(by)); return 1; }})()")
    await wait_done(pg)
    hint = await ev(pg, "document.querySelector('#hint').textContent")
    m = await area_of(pg, f"d=>d.id>={n0}")
    if 'dbg' in sys.argv: print('      ', o, a, bs, '->', hint[:60], await ev(pg, "JSON.stringify(S.decals.map(d=>[d.name, d.partOf?'part':'', d.holeOf??'']))"), flush=True)
    names = json.loads(await ev(pg, f"JSON.stringify(S.decals.filter(d=>d.id>={n0} && !d.holeOf && !d.partOf).map(d=>d.name))"))
    return m, names, hint
async def mkcopy(pg, src, name):
    await ev(pg, "(()=>{ const s=S.decals.find(d=>d.name==='"+src+"'&&!d.holeOf&&!d.partOf); S.mirrorDefault=!!s.mirror; const d={id:S.nextId++, name:'"+name+"', color:'#888888', ctrl:(s._orig||s.ctrl).map(c=>({...c,p:c.p.slice()})), closed:true, flip:false, mirror:false, side:0, res:null, twin:null, obj:[]}; S.decals.push(d); mirrorNewDecal(d); solveNow(d); return 1; })()")
async def drop_copies(pg): await ev(pg, "S.decals=S.decals.filter(d=>!/copy/.test(d.name)); 1")
async def undo_to(pg, nh):
    while await ev(pg, "HIST.undo.length") > nh: await ev(pg, "undo(); 1"); await pg.wait_for_timeout(250)
    await pg.wait_for_timeout(1500)

async def setup(pg, ak, am, bm, lay):
    await load(pg, '/tmp/gl/sworks.fbx')
    await ev(pg, "try{localStorage.setItem('decal-studio-boolkeep','apply')}catch(e){}; 1")
    if ak == 'wrap':
        X, Y = 750, 358
        await pg.evaluate("document.querySelector('#modeArea').click()"); await pg.wait_for_timeout(300)
        await pg.mouse.move(X, Y); await pg.wait_for_timeout(1500); await pg.mouse.click(X, Y)
        for i in range(400):
            await pg.wait_for_timeout(500)
            if await ev(pg, "S.areaPend && S.areaPend.what ? 1 : 0"): break
        await ev(pg, "areaKeep(); holeSugEnd(); setMode('edit'); S.decals[0].name='Main'; 1"); await pg.wait_for_timeout(1200)
        fr = "tubeFrame(S.decals[0]._tube,false)"
    else:
        fr = "(()=>{ const h=pickAt(750,358); const p=areaPlan({face:h.face, p:h.p}); return tubeFrame(p.tb,false); })()"
    mir = {'T': ['true', 'true'], 'F': ['false', 'false'], 'mix': ['true', 'false']}[bm]
    # details: two across the main shape's edge (a wrap: two inside it), apart or overlapping each other; or one strip right across
    lays = {'apart': [(-32, -8), (8, 32)], 'overlap': [(-20, 8), (-6, 22)], 'split': [(-6, 6)]}[lay]
    return await ev(pg, f"""(()=>{{ const F={fr}, pl=mirrorPlane(); const A0=S.decals[0];
      const ss = A0 ? A0.ctrl.map(c=>tubeLocal(F,c.p).s) : null; const sm = ss ? (Math.max(...ss)+Math.min(...ss))/2 : (F[0].s+F[F.length-1].s)/2;
      let top=null, sid=null; const cy=tubeAtS(F,sm).c[1]; for (let a=0;a<6.283;a+=0.01){{ const h=tubeWorld(F,sm,a); if(!h) continue; const y=h.point[1], z=h.point[pl.k]-pl.c; if(y>cy && (!top||Math.abs(z)<top.z)) top={{a,z:Math.abs(z)}}; if(!sid||z>sid.z) sid={{a,z}}; }}
      const mk=(s0,s1,a0,a1,name,col,mir)=>{{ const pts=[[s0,a0],[s1,a0],[s1,a1],[s0,a1]].map(([s,a])=>{{ const h=tubeWorld(F,s,a); return {{p:h.point, face:h.face, type:'corner'}}; }});
        S.mirrorDefault=mir; const d={{ id:S.nextId++, name, color:col, ctrl:pts, closed:true, flip:false, mirror:false, side:0, res:null, twin:null, obj:[], _orig:pts.map(c=>({{...c,p:c.p.slice()}})) }}; S.decals.push(d); mirrorNewDecal(d); solveNow(d); return d; }};
      let A=A0;
      if ('{ak}'==='patch') A=mk(sm-40,sm+40,sid.a-0.5,sid.a+0.5,'Main','#E5007E',{'true' if am else 'false'});
      if ('{ak}'==='cross') A=mk(sm-40,sm+40,top.a-0.5,top.a+0.5,'Main','#E5007E',{'true' if am else 'false'});
      const split='{lay}'==='split';
      const bA = '{ak}'==='cross' ? (split ? [top.a-0.9, top.a+0.9] : [top.a+0.25, top.a+0.9]) : '{ak}'==='patch' ? (split ? [sid.a-0.9, sid.a+0.9] : [sid.a+0.3, sid.a+0.9]) : [sid.a-0.3, sid.a+0.3];
      const L={json.dumps(lays)}, M=[{mir[0]}, {mir[1]}], cols=['#0A84FF','#30D158'];
      const Bs=L.map((r,i)=>mk(sm+r[0], sm+r[1], bA[0], bA[1], 'Detail '+(i+1), cols[i], M[i]));
      return JSON.stringify({{A:[A.name, !!A.mirror, !!A.mergedMap, A.res&&(A.res.error||Math.round(A.res.area))], B:Bs.map(B=>[!!B.mirror, B.res&&(B.res.error||Math.round(B.res.area))])}}); }})()""")

def chk(label, got, want, tol):
    ok = all(abs(g - w) <= tol for g, w in zip(got, want))
    print(f'    {label:44s} {got} vs {want} {"PASS" if ok else "FAIL"}', flush=True); return ok

async def f(pg):
    for ak, am, bm, lay in CONFIGS:
        try: info = json.loads(await setup(pg, ak, am, bm, lay))
        except Exception as e: print('CONFIG', ak, am, bm, lay, 'SETUP EXC', str(e)[:200], flush=True); continue
        Amir = info['A'][1]; span = ak == 'wrap' or (ak == 'cross' and not Amir)
        nb = len(info['B']); bn = [f'Detail {i+1}' for i in range(nb)]
        A = (await area_of(pg, "d=>d.name==='Main'"))['a']
        Bv = [(await area_of(pg, f"d=>d.name==='{n}'"))['a'] for n in bn]
        # a one-sided detail on a mirrored main shape acts on both sides
        # (a one-sided strip right across the centre: half of it on each side)
        Bact = [([sum(b) / 2] * 2 if (ak == 'cross' and lay == 'split') else [max(b)] * 2) if (Amir and not info['B'][i][0]) else b for i, b in enumerate(Bv)]
        print(f'CONFIG main={ak} {info} lay={lay} | A {A} B {Bv}', flush=True)
        T = (lambda v: [sum(v)]) if span else (lambda v: v)
        # measured against what changes (the details), plus a little of the main shape: 3% of a 49,000 mm² wrap hid a 350 mm² miss
        tol = lambda Aa, Bb: (0.03 * sum(Bb) + 0.002 * sum(Aa)) / (1 if span else 2) + 10
        nh = await ev(pg, "HIST.undo.length")
        # single overlaps, each checked earlier: the reference for the multi-piece results
        I = []
        for n in bn:
            m, names, hint = await op(pg, 'intersection', 'Main', [n]); I.append(m['a']); await undo_to(pg, nh)
        if lay == 'overlap':
            # where the two details overlap each other, as they stand next to the main shape: on both sides when the main shape is
            # mirrored, otherwise only where a one-sided detail is (so that one goes first)
            o1, o2 = ('Detail 2', 'Detail 1') if bm == 'mix' else ('Detail 1', 'Detail 2')
            m, _, _ = await op(pg, 'intersection', o1, [o2]); B12 = m['a']; await undo_to(pg, nh)
            if Amir: B12 = [max(B12)] * 2
            # A with detail 1, then each piece of that with (a copy of) detail 2
            for k in (1, 2): await mkcopy(pg, 'Detail 2', f'D2 copy {k}')
            n00 = await ev(pg, "S.nextId"); m, n1, _ = await op(pg, 'intersection', 'Main', ['Detail 1'])
            # only what the second step made counts: a piece the other detail doesn't reach shares nothing (the app says so and
            # leaves it alone)
            I12 = [0, 0]
            for k, p in enumerate(n1[:2]): mm, _, _ = await op(pg, 'intersection', p, [f'D2 copy {k+1}']); I12 = [x + y for x, y in zip(I12, mm['a'])]
            await undo_to(pg, nh); await drop_copies(pg); nh = await ev(pg, "HIST.undo.length")
        else: B12 = [0, 0]; I12 = [0, 0]
        add = lambda *vs: [sum(x) for x in zip(*vs)]; neg = lambda v: [-x for x in v]
        sumB = add(*Bact) if nb > 1 else Bact[0]; sumI = add(*I) if nb > 1 else I[0]
        R = {}
        for o in ['difference', 'intersection', 'union']:
            m, names, hint = await op(pg, o, 'Main', bn); R[o] = (m, names, hint); await undo_to(pg, nh)
            print(f'  {o:12s} all at once: {m["a"]} {len(names)} piece(s) {m["errs"] or ""} | {hint[:70]}', flush=True)
        D, Iall, U = R['difference'][0]['a'], R['intersection'][0]['a'], R['union'][0]['a']
        # reference: what the pieces add up to (B1 and B2 counted once where they overlap)
        wantD = add(A, neg(sumI), I12); wantU = add(A, sumB, neg(sumI), I12, neg(B12))
        ok = chk('subtract = A - overlaps', T(D), T(wantD), tol(A, sumB))
        ok &= chk('union = A + details - overlaps', T(U), T(wantU), tol(A, sumB))
        if lay == 'apart' or lay == 'split' and nb == 1:
            if nb > 1: ok &= chk('intersect (no common part) gives nothing', T(Iall), [0] * len(T(Iall)), 10)
            else: ok &= chk('intersect = overlap', T(Iall), T(I[0]), tol(A, sumB))
        else: ok &= chk('intersect = part shared by all', T(Iall), T(I12), tol(A, sumB))
        if lay == 'split': ok &= chk('subtract splits it in two pieces', [len(R['difference'][1])], [2], 0)
        # step by step: the same result one detail at a time, each step applied first
        if nb == 1:  # a copy of the strip, to put the pieces back together with afterwards (the strip itself is used up by the cut)
            await mkcopy(pg, 'Detail 1', 'Strip copy')
        n00 = await ev(pg, "S.nextId"); every = lambda: area_of(pg, f"d=>d.id>={n00}")
        m1, n1, _ = await op(pg, 'difference', 'Main', [bn[0]])
        if nb > 1:
            m2, n2, h = await op(pg, 'difference', n1[0], [bn[1]]); m2 = await every()
            ok &= chk('subtract one by one = all at once', T(m2['a']), T(D), tol(A, sumB))
            await undo_to(pg, nh)
            n00 = await ev(pg, "S.nextId")
            m1, n1, _ = await op(pg, 'union', 'Main', [bn[0]]); m2, n2, h = await op(pg, 'union', n1[0], n1[1:] + [bn[1]]); m2 = await every()
            ok &= chk('union one by one = all at once', T(m2['a']), T(U), tol(A, sumB))
        else:
            # the two pieces left by the cut: put back together with the strip, as one Boolean with several pieces
            m2, n2, h = await op(pg, 'union', n1[0], n1[1:] + ['Strip copy'])
            ok &= chk('pieces + strip united = A + strip', T(m2['a']), T(wantU), tol(A, sumB))
            # (a mirrored strip on a one-sided main shape leaves its mirror image as a piece of its own)
            ok &= chk('... in one piece (plus the strip\'s mirror image)', [len(n2)], [2 if (not Amir and bm == 'T' and ak != 'cross') else 1], 0)
        await undo_to(pg, nh)
        print(f'  => {"ALL PASS" if ok else "SOME FAIL"}', flush=True)
asyncio.run(run(f))
