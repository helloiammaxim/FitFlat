import asyncio, json, sys
from h import *
# Boolean with the detail in every placement: inside the main shape (a hole), across its edge (a notch), across the centre
# line, drawn on the far side only, and apart from it; for every main-shape kind and the detail's mirror on/off.
# Checks: Subtract + Intersect = main shape (they split it), Union is at least the main shape, and the film drawn on the
# model matches the flat pieces (the cut file) for every result.
_src = open('/tmp/gl/bmulti.py').read().split('async def setup')[0]
_src = '\n'.join(l for l in _src.split('\n') if not l.startswith('sel =') and not l.startswith('from h') and not l.startswith('CONFIGS') and not l.startswith('KINDS'))
exec(_src)
KINDS = [('patch', True), ('patch', False), ('cross', True), ('wrap', None)]
PLACES = ['inside', 'edge', 'centre', 'far', 'apart']
CONFIGS = [(k, am, bm, pl) for k, am in KINDS for bm in [True, False] for pl in PLACES]
sel = [int(x) for x in sys.argv[1].split(',')]

FILL = r"""((test)=>{ const ra=r=>{ let t=0; for(let i=0;i<r.length;i++){const p=r[i],q=r[(i+1)%r.length]; t+=p[0]*q[1]-q[0]*p[1];} return Math.abs(t/2); };
  const out=[]; for (const d of S.decals) { if (!test(d) || d.partOf || d.holeOf || !d.res || d.res.error) continue;
    let fill=0; for (const o of d.obj) { const g=o.geometry; if (!o.isMesh || !g?.attributes?.position) continue; const P=g.attributes.position.array; if (P.length%9) continue;
      for (let i=0;i<P.length;i+=9){ const a=[P[i+3]-P[i],P[i+4]-P[i+1],P[i+5]-P[i+2]], b=[P[i+6]-P[i],P[i+7]-P[i+1],P[i+8]-P[i+2]]; fill+=Math.hypot(a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])/2; } }
    let sheet=0, holes=0; for (const p of solvedPieces()) if (p.decal===d) { sheet += ra(p.poly) - (p.holes||[]).reduce((t,h)=>t+ra(h),0); holes += (p.holes||[]).length; }
    out.push([d.name, Math.round(fill), Math.round(sheet), holes, !!d.mirror, !!d.mergedMap]); }
  return JSON.stringify(out); })"""

async def setup(pg, ak, am, bm, place):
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
    return await ev(pg, f"""(()=>{{ const F={fr}, pl=mirrorPlane(); const A0=S.decals[0];
      const ss = A0 ? A0.ctrl.map(c=>tubeLocal(F,c.p).s) : null; const sm = ss ? (Math.max(...ss)+Math.min(...ss))/2 : (F[0].s+F[F.length-1].s)/2, sh = ss ? (Math.max(...ss)-Math.min(...ss))/2 : 40;
      let top=null, sid=null; const cy=tubeAtS(F,sm).c[1]; for (let a=0;a<6.283;a+=0.01){{ const h=tubeWorld(F,sm,a); if(!h) continue; const y=h.point[1], z=h.point[pl.k]-pl.c; if(y>cy && (!top||Math.abs(z)<top.z)) top={{a,z:Math.abs(z)}}; if(!sid||z>sid.z) sid={{a,z}}; }}
      const mk=(s0,s1,a0,a1,name,col,mir,far)=>{{ const pts=[[s0,a0],[s1,a0],[s1,a1],[s0,a1]].map(([s,a])=>{{ let h=tubeWorld(F,s,a); if(!h) return null; if(far) h=Core.closestPoint(S.model.mesh,S.model.grid,reflect(h.point),80); return {{p:h.point.slice(), face:h.face, type:'corner'}}; }});
        if (pts.some(p=>!p)) return null; if (far) pts.reverse();
        S.mirrorDefault=mir; const d={{ id:S.nextId++, name, color:col, ctrl:pts, closed:true, flip:false, mirror:false, side:0, res:null, twin:null, obj:[] }}; S.decals.push(d); mirrorNewDecal(d); solveNow(d); return d; }};
      let A=A0, c;
      if ('{ak}'==='patch') {{ c=sid.a; A=mk(sm-40,sm+40,c-0.5,c+0.5,'Main','#E5007E',{'true' if am else 'false'}); }}
      else if ('{ak}'==='cross') {{ c=top.a; A=mk(sm-40,sm+40,c-0.5,c+0.5,'Main','#E5007E',true); }}
      else c=sid.a;
      const P={{
        patch: {{ inside:[-15,15,c-0.2,c+0.2], edge:[-15,15,c+0.3,c+0.9], centre:[-15,15,top.a-0.3,top.a+0.3], far:[-15,15,c-0.2,c+0.2,1], apart:[45,65,c-0.2,c+0.2] }},
        cross: {{ inside:[-15,15,c+0.1,c+0.35], edge:[-15,15,c+0.3,c+0.9], centre:[-15,15,c-0.25,c+0.25], far:[-15,15,c-0.35,c-0.1], apart:[45,65,c+0.1,c+0.35] }},
        wrap:  {{ inside:[-15,15,c-0.2,c+0.2], edge:[sh-10,sh+10,c-0.2,c+0.2], centre:[-15,15,top.a-0.25,top.a+0.25], far:[-15,15,c-0.2,c+0.2,1], apart:[sh+12,sh+30,c-0.2,c+0.2] }} }}['{ak}']['{place}'];
      const B=mk(sm+P[0],sm+P[1],P[2],P[3],'Detail','#0A84FF',{'true' if bm else 'false'},!!P[4]);
      if (!B) return JSON.stringify({{skip:'detail off the tube'}});
      return JSON.stringify({{A:[!!A.mirror, !!A.mergedMap, A.res&&(A.res.error||Math.round(A.res.area))], B:[!!B.mirror, !!B.mergedMap, B.res&&(B.res.error||Math.round(B.res.area)), B.twin&&B.twin.res&&Math.round(B.twin.res.area)]}}); }})()""")

async def f(pg):
    for i in sel:
        ak, am, bm, place = CONFIGS[i]
        try: info = json.loads(await setup(pg, ak, am, bm, place))
        except Exception as e: print(f'#{i} {ak} {am} {bm} {place}: SETUP EXC', str(e)[:200], flush=True); continue
        if 'skip' in info: print(f'#{i} {ak} mainMirror={am} detailMirror={bm} {place}: skipped ({info["skip"]})', flush=True); continue
        A = sum((await area_of(pg, "d=>d.name==='Main'"))['a'])
        print(f'#{i} {ak} mainMirror={am} detailMirror={bm} {place} | {info} | main {A}', flush=True)
        nh = await ev(pg, "HIST.undo.length"); R = {}; ok = True
        for o in ['difference', 'intersection', 'union']:
            n0 = await ev(pg, "S.nextId")
            m, names, hint = await op(pg, o, 'Main', ['Detail'])
            fills = json.loads(await ev(pg, f"{FILL}(d=>d.id>={n0})"))
            R[o] = (sum(m['a']), names, hint)
            print(f'  {o:12s} {sum(m["a"]):6d} mm2, {len(names)} piece(s) | {hint[:60]}', flush=True)
            for nm, fill, sheet, holes, mir, jn in fills:
                good = abs(fill - sheet) <= 0.03 * sheet + 8
                ok &= good
                print(f'      {nm}: film on model {fill} vs flat {sheet} mm2, {holes} hole(s) {"OK" if good else "MISMATCH"}', flush=True)
            await undo_to(pg, nh)
        D, I, U = (R[o][0] for o in ['difference', 'intersection', 'union'])
        if not R['difference'][1]: D = A  # nothing made: the shapes don't touch, the main shape stays as it was
        tol = 0.01 * A + 0.06 * sum(x for x in info['B'][2:4] if isinstance(x, (int, float))) + 8
        g1 = abs(D + I - A) <= tol; g2 = (U >= A - tol) or not R['union'][1]
        ok &= g1 and g2
        print(f'    subtract + intersect = main: {D}+{I}={D+I} vs {A} {"PASS" if g1 else "FAIL"}; union >= main: {U} {"PASS" if g2 else "FAIL"}', flush=True)
        print(f'  => {"ALL PASS" if ok else "SOME FAIL"}', flush=True)
asyncio.run(run(f))
