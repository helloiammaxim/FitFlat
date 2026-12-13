import asyncio, json, sys
from h import *
CONFIGS = [(ak, am, bm) for ak, ams in [('patch',[True,False]),('cross',[True,False]),('wrap',[False])] for am in ams for bm in [True,False]]
CONFIGS += [('stay', None, True), ('stay', None, False)]
lo, hi = int(sys.argv[1]), int(sys.argv[2]); CONFIGS = CONFIGS[lo:hi]
AREAS = r"""(()=>{ const pl=mirrorPlane(); const sd=r=>Math.sign(r.samples.reduce((t,q)=>t+q.point[pl.k]-pl.c,0))>0?1:0; const B=self.__B; const a=[0,0], errs=[];
  const ra=r=>{ let t=0; for(let i=0;i<r.length;i++){const p=r[i],q=r[(i+1)%r.length]; t+=p[0]*q[1]-q[0]*p[1];} return Math.abs(t/2); };
  for (const d of S.decals) if (!d.partOf && !d.holeOf && d !== B && d.res && d.res.error) errs.push(d.name+': '+d.res.error);
  for (const p of solvedPieces()) { const d=p.decal; if (!d || d===B || d.partOf) continue; const ar = ra(p.poly) - (p.holes||[]).reduce((t,h)=>t+ra(h),0);
    if (d.mergedMap) { a[0]+=ar/2; a[1]+=ar/2; continue; } const r = p.id[0]==='m' ? d.twin && d.twin.res : d.res; if (r) a[sd(r)]+=ar; }
  const b=[0,0]; if (B && B.res&&!B.res.error) b[sd(B.res)]+=B.res.area; if (B && B.mirror&&B.twin?.res&&!B.twin.res.error) b[sd(B.twin.res)]+=B.twin.res.area;
  return JSON.stringify({a:a.map(Math.round), b:b.map(Math.round), errs}); })()"""
MEASURE = r"""(()=>{ const pl=mirrorPlane(), T=S.model.mesh.tri, P=S.model.mesh.pos, AR=S.model.topo.area, side=f=>((P[3*T[3*f]+pl.k]+P[3*T[3*f+1]+pl.k]+P[3*T[3*f+2]+pl.k])/3-pl.c)>0?1:0;
  const facesOf=d=>{ const s=new Set(); for(const r of [d.res, d.mirror&&!d.mergedMap?d.twin?.res:null]) if(r&&!r.error) for(const f of r.insideFaces) s.add(f); return s; };
  const film=new Set(), B=self.__B; for (const d of S.decals) { if (d===B||d.partOf||d.holeOf||d.hidden) continue; for (const f of facesOf(d)) film.add(f); }
  for (const h of S.decals) { if (!h.holeOf || h.hidden) continue; const o=S.decals.find(x=>x.id===h.holeOf); if(!o||o===B||o.partOf) continue; for (const f of facesOf(h)) film.delete(f); }
  const sum=st=>{ const a=[0,0]; for(const f of st) a[side(f)]+=AR[f]; return a.map(v=>Math.round(v)); };
  self.__film=film; return JSON.stringify({film:sum(film), errs:S.decals.filter(d=>d.res&&d.res.error).map(d=>d.name+': '+d.res.error)}); })()"""
EXPECT = r"""(()=>{ const pl=mirrorPlane(), T=S.model.mesh.tri, P=S.model.mesh.pos, AR=S.model.topo.area, side=f=>((P[3*T[3*f]+pl.k]+P[3*T[3*f+1]+pl.k]+P[3*T[3*f+2]+pl.k])/3-pl.c)>0?1:0;
  const B=self.__B, A=self.__film, Am=self.__Amir; const cp=[]; if(B.res&&!B.res.error) cp.push(new Set(B.res.insideFaces)); if(B.mirror&&B.twin?.res&&!B.twin.res.error) cp.push(new Set(B.twin.res.insideFaces));
  const Bc=[0,0], Ov=[0,0], An=[0,0]; const all=new Set(); for(const c of cp) for(const f of c) all.add(f);
  for(const f of all){ const s=side(f); Bc[s]+=AR[f]; if(A.has(f)) Ov[s]+=AR[f]; } for(const f of A) An[side(f)]+=AR[f];
  if (Am && !B.mirror) { const bs = Bc[0] > Bc[1] ? 0 : 1; Bc[1-bs]=Bc[bs]; Ov[1-bs]=Ov[bs]; } // a one-sided detail on a mirrored decal acts on both sides
  return JSON.stringify({A:An.map(Math.round), Bc:Bc.map(Math.round), Ov:Ov.map(Math.round)}); })()"""
async def setup(pg, ak, am, bm):
    await load(pg, '/tmp/gl/sworks.fbx')
    await ev(pg, "try{localStorage.setItem('decal-studio-boolkeep','apply')}catch(e){}; 1")
    if ak in ('wrap', 'stay'):
        X, Y = (750, 358) if ak == 'wrap' else (530, 500)
        await pg.evaluate("document.querySelector('#modeArea').click()"); await pg.wait_for_timeout(300)
        await pg.mouse.move(X, Y); await pg.wait_for_timeout(1500); await pg.mouse.click(X, Y)
        for i in range(400):
            await pg.wait_for_timeout(500)
            if await ev(pg, "S.areaPend && S.areaPend.what ? 1 : 0"): break
        await ev(pg, "areaKeep(); holeSugEnd(); setMode('edit'); 1"); await pg.wait_for_timeout(1200)
        fr = "tubeFrame(S.decals[0]._tube,false)"
    else:
        fr = "(()=>{ const h=pickAt(750,358); const p=areaPlan({face:h.face, p:h.p}); return tubeFrame(p.tb,false); })()"
    return await ev(pg, f"""(()=>{{ const F={fr}, pl=mirrorPlane(); const A0=S.decals[0];
      const ss = A0 ? A0.ctrl.map(c=>tubeLocal(F,c.p).s) : null; const sm = ss ? (Math.max(...ss)+Math.min(...ss))/2 : (F[0].s+F[F.length-1].s)/2;
      let top=null, sid=null; const cy=tubeAtS(F,sm).c[1]; for (let a=0;a<6.283;a+=0.01){{ const h=tubeWorld(F,sm,a); if(!h) continue; const y=h.point[1], z=h.point[pl.k]-pl.c; if(y>cy && (!top||Math.abs(z)<top.z)) top={{a,z:Math.abs(z)}}; if(!sid||z>sid.z) sid={{a,z}}; }}
      const mk=(s0,s1,a0,a1,name,col,mir)=>{{ const pts=[[s0,a0],[s1,a0],[s1,a1],[s0,a1]].map(([s,a])=>{{ const h=tubeWorld(F,s,a); return {{p:h.point, face:h.face, type:'corner'}}; }});
        S.mirrorDefault=mir; const d={{ id:S.nextId++, name, color:col, ctrl:pts, closed:true, flip:false, mirror:false, side:0, res:null, twin:null, obj:[] }}; S.decals.push(d); mirrorNewDecal(d); solveNow(d); return d; }};
      let A=A0;
      if ('{ak}'==='patch') A=mk(sm-40,sm+40,sid.a-0.5,sid.a+0.5,'Main','#E5007E',{'true' if am else 'false'});
      if ('{ak}'==='cross') A=mk(sm-40,sm+40,top.a-0.5,top.a+0.5,'Main','#E5007E',{'true' if am else 'false'});
      const bA = '{ak}'==='cross' ? [top.a+0.25, top.a+0.9] : '{ak}'==='patch' ? [sid.a+0.3, sid.a+0.9] : [sid.a-0.3, sid.a+0.3];
      const B=mk(sm-10,sm+25,bA[0],bA[1],'Detail','#0A84FF',{'true' if bm else 'false'});
      self.__A=A; self.__B=B; self.__Amir=!!A.mirror;
      return JSON.stringify({{A:[A.name, !!A.mirror, !!A.mergedMap, A.res&&(A.res.error||Math.round(A.res.area))], B:[!!B.mirror, B.res&&(B.res.error||Math.round(B.res.area)), B.twin&&B.twin.res&&Math.round(B.twin.res.area)]}}); }})()""")
def self_mir_b(info, bm): return True
async def f(pg):
    for ak, am, bm in CONFIGS:
        try:
            info = await setup(pg, ak, am, bm)
        except Exception as e:
            print('CONFIG', ak, am, bm, 'SETUP EXC', str(e)[:200], flush=True); continue
        base = json.loads(await ev(pg, AREAS))
        if 'shots' in sys.argv: print('    start', await ev(pg, "JSON.stringify(S.decals.map(d=>[d.name, !!d.mirror, !!d.mergedMap, d.side, d.res&&(d.res.error||Math.round(d.res.area)), d.twin&&d.twin.res&&Math.round(d.twin.res.area)]))"))
        print(f'CONFIG A={ak} {info} Bmir={bm} | A {base["a"]} B {base["b"]}', flush=True)
        R = {}
        for op in ['difference', 'intersection', 'union']:
            nh = await ev(pg, "HIST.undo.length")
            await ev(pg, f"(()=>{{ runBoolean('{op}', self.__A, [self.__B]); return 1; }})()")
            for i in range(300):
                await pg.wait_for_timeout(250)
                if i > 4 and await ev(pg, "S.decals.every(d=>d.res) && !S.busy && !document.querySelector('dialog[open]') ? 1 : 0"): break
            await pg.wait_for_timeout(600)
            hint = await ev(pg, "document.querySelector('#hint').textContent")
            m = json.loads(await ev(pg, AREAS)); R[op] = m['a']
            if 'shots' in sys.argv:
                await ev(pg, "(()=>{ setActive(null); const A=self.__A; const sm=A.res? A.res.samples : S.decals[0].res.samples; const c=[0,1,2].map(k=>sm.reduce((t,q)=>t+q.point[k],0)/sm.length); const t=new THREE.Vector3(...c); controls.target.copy(t); camera.position.set(t.x, t.y+160, t.z+1); camera.up.set(0,1,0); camera.lookAt(t); controls.update(); wake(400); return 1; })()")
                await pg.wait_for_timeout(1200); await pg.screenshot(path=f'/tmp/gl/bf_{op}.png', clip={'x':200,'y':150,'width':800,'height':560})
                if op == 'difference':
                    await ev(pg, "document.querySelector('[data-tab=sheet], #tabSheet, .ptabs [data-p=sheet]')?.click(); renderSheet(); 1"); await pg.wait_for_timeout(800)
                    print('    sheetsvg', await ev(pg, "(()=>{ try { const ps=solvedPieces(); const r=cutSheetSVG(ps); const t=typeof r==='string'?r:(r.svg||r.text||JSON.stringify(r).slice(0,0)); const paths=(t.match(/<path[^>]*>/g)||[]); return ps.length+' pieces; '+paths.length+' paths; subpaths per path: '+paths.map(p=>((p.match(/ d=\"([^\"]*)\"/)||[,''])[1].match(/[Mm]/g)||[]).length).join(','); } catch(e) { return 'ERR '+e.message; } })()"))
                    await pg.screenshot(path='/tmp/gl/bf_sheet.png')
                print('    outl', await ev(pg, "JSON.stringify(S.decals.map(d=>{ const r=d.res; const o=r.outline||[]; let a=0; for(let i=0;i<o.length;i++){const p=o[i],q=o[(i+1)%o.length]; a+=p[0]*q[1]-q[0]*p[1];} const flat=(r.uv||r.flat); let fa=0; const T=S.model.mesh.tri; return {n:d.name, area:Math.round(r.area), outlineArea:Math.round(Math.abs(a/2)), nOut:o.length, rings:(r.outlines||r.rings||[]).length, nIn:r.insideFaces.length, merged:!!r.merged, ctrlN:d.ctrl.length}; }))"))
                print('    res', await ev(pg, "JSON.stringify(S.decals.map(d=>({n:d.name, keys:d.res?Object.keys(d.res).filter(k=>/hole|area|inner|ring/i.test(k)):null, holesN:(d.res&&d.res.holes||[]).length, kids:S.decals.filter(h=>h.holeOf===d.id).map(h=>[h.name,!!h.hidden,!!h.partOf]), all:S.decals.length})))"))
                print('    decals', await ev(pg, "JSON.stringify(S.decals.map(d=>[d.name, !!d.mirror, !!d.mergedMap, d.partOf?'part':'', d.holeOf??'', d.liveOf??'', d.res&&(d.res.error||Math.round(d.res.area))]))"))
            print(f'  {op:12s} result {m["a"]} {m["errs"] or ""} | {hint[:80]}', flush=True)
            # back to the start
            while await ev(pg, "HIST.undo.length") > nh: await ev(pg, "undo(); 1"); await pg.wait_for_timeout(300)
            await pg.wait_for_timeout(1500)
            await ev(pg, "self.__A=S.decals.find(d=>d.name===self.__A.name && !d.holeOf) || S.decals[0]; self.__B=S.decals.find(d=>d.name==='Detail'); 1")
        A, Bv, D, I, U = base['a'], base['b'], R.get('difference'), R.get('intersection'), R.get('union')
        if base['b'] != [0,0] and self_mir_b(info, bm): pass
        Amir = json.loads(info)['A'][1]
        span = ak == 'wrap' or (ak == 'cross' and not Amir)
        if span: A, Bv, D, I, U = [sum(A)], [sum(Bv)], [sum(D)], [sum(I)], [sum(U)]
        for sd in range(len(A)):
            Bs = Bv[sd] if not (Amir and not bm) else max(Bv)
            tol = 0.03 * (A[sd] + Bs) + 10
            c1 = abs(D[sd] + I[sd] - A[sd]) <= tol; c2 = abs(U[sd] - (A[sd] + Bs - I[sd])) <= tol
            print(f'  {"total" if span else "side "+str(sd)}: subtract+intersect={D[sd]+I[sd]} vs A {A[sd]} {"PASS" if c1 else "FAIL"} | union {U[sd]} vs {A[sd]+Bs-I[sd]} {"PASS" if c2 else "FAIL"} | overlap {I[sd]}', flush=True)
asyncio.run(run(f))
