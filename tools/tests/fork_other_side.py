import asyncio, json
from h import *
VIEW = """((dir, only)=>{ setActive(null); const ds=S.decals.filter(d=>!d.holeOf && (!only || d.name===only)); const pts=ds.flatMap(d=>d.res&&d.res.samples?d.res.samples.map(q=>q.point):d.ctrl.map(c=>c.p)); const c=[0,1,2].map(k=>pts.reduce((s,p)=>s+p[k],0)/pts.length);
  const r=Math.max(25,...pts.map(p=>Math.hypot(p[0]-c[0],p[1]-c[1],p[2]-c[2]))); const L=Math.hypot(...dir), dist=r/Math.sin(THREE.MathUtils.degToRad(FOV/2))*1.05;
  controls.target.set(...c); camera.position.set(c[0]+dir[0]/L*dist, c[1]+dir[1]/L*dist, c[2]+dir[2]/L*dist); camera.up.set(0,1,0); camera.lookAt(controls.target); controls.update(); wake(400); return 1; })"""
async def shots(pg, tag):
    for nm, d in [('a', '[0,0,1]'), ('b', '[0,0,-1]')]:
        await ev(pg, f"{VIEW}({d})"); await pg.wait_for_timeout(1500); await pg.screenshot(path=f'/tmp/gl/fk_{tag}_{nm}.png', clip={'x':0,'y':100,'width':1060,'height':760})
async def f(pg):
    await load(pg, '/tmp/gl/sworks.fbx')
    await pg.evaluate("document.querySelector('#modeArea').click()"); await pg.wait_for_timeout(300)
    x,y=965,520
    await pg.mouse.move(x,y); await pg.wait_for_timeout(1500); await pg.mouse.click(x,y)
    for i in range(160):
        await pg.wait_for_timeout(500)
        if await ev(pg, "!S.busy && !!S.areaPend && !!S.areaPend.what"): break
    print(await ev(pg, """(()=>{ const ds=S.decals.filter(d=>S.areaPend.ids.includes(d.id)); return JSON.stringify(ds.map(d=>{
      const T=d._tube, F=T?tubeFrame(T,false):null; const ext=(ctrl)=>{ if(!F) return null; const ss=ctrl.map(c=>tubeLocal(F,c.p).s); return [Math.round(Math.min(...ss)), Math.round(Math.max(...ss))]; };
      return {name:d.name, mirror:d.mirror, only:d.only||'', area:d.res&&Math.round(d.res.area), str:d.res&&+(d.res.stretchMax*100).toFixed(1),
        twin: d.twin ? {area:d.twin.res&&Math.round(d.twin.res.area), str:d.twin.res&&+(d.twin.res.stretchMax*100).toFixed(1), own: !!d.twinOwn || !!d._twinPlan, ext: ext(d.twin.ctrl.map(c=>({p:reflect(c.p)})))} : null, ext: ext(d.ctrl), keys:Object.keys(d).filter(k=>/twin|tube|plan|other/i.test(k))}; })) + ' | ' + $('#apWhat').textContent; })()"""))
    print('mirror walk:', await ev(pg, """(()=>{ const tb=S.decals[0]._tube, pl=mirrorPlane(), NA=tb.NA; let off=0, all=0, hist=[0,0,0,0,0,0];
      for (const sl of tb.slices) for (let i=0;i<NA;i++){ const q=sl.ring[(NA-i)%NA], rp=reflect(q.p), h=Core.closestPoint(S.model.mesh,S.model.grid,rp,Math.max(5,q.r)); const d=h?Math.hypot(h.point[0]-rp[0],h.point[1]-rp[1],h.point[2]-rp[2]):99; all++; hist[d<0.4?0:d<1?1:d<2?2:d<5?3:d<10?4:5]++; }
      const m=typeof mirrorTube==='function'?mirrorTube(tb):null, p=m&&tubePlan(m); return JSON.stringify({plane:pl, R:tb.R, slices:tb.slices.length, hist, all, mt:!!m, plan:p?{len:Math.round(p.len)}:null}); })()"""))
    await shots(pg, 'pre')
    await pg.click('#apApply')
    for i in range(200):
        await pg.wait_for_timeout(500)
        if await ev(pg, "!S.busy"): break
    print('raw details', await ev(pg, """(()=>{ const o=S.decals.find(d=>d.name==='Tube wrap 1 other side'); const F=tubeFrame(o._tube,false);
      const L=x=>{ const l=tubeLocal(F,x.cen); return [Math.round(l.s), Math.round(((l.a%(2*Math.PI))+2*Math.PI)%(2*Math.PI)/(2*Math.PI)*36)]; };
      return JSON.stringify(findDetails(o.res, holeOpt.ang).map(x=>({at:L(x), open:!!x.open, edge:!!x.edge, len:Math.round(2*(x.half||0)), wid:Math.round(2*(x.wid||0)), h:x.h&&+x.h.toFixed(1), faces:x.faces&&x.faces.length}))); })()"""))
    print('inward', await ev(pg, """(()=>{ const out={}; for (const o of S.decals.filter(d=>!d.holeOf)) { const F=tubeFrame(o._tube,false), T=S.model.mesh.tri, P=S.model.mesh.pos, N=S.model.topo.normal, A=S.model.topo.area; let inA=0, tot=0; const where=[];
      for (const f of o.res.insideFaces) { const c=[0,1,2].map(k=>(P[3*T[3*f]+k]+P[3*T[3*f+1]+k]+P[3*T[3*f+2]+k])/3), l=tubeLocal(F,c), q=tubeAtS(F,l.s), r=[c[0]-q.c[0],c[1]-q.c[1],c[2]-q.c[2]], d=r[0]*N[3*f]+r[1]*N[3*f+1]+r[2]*N[3*f+2]; tot+=A[f]; if (d<0) { inA+=A[f]; where.push(Math.round(l.s)); } }
      where.sort((a,b)=>a-b); out[o.name]={inwardArea:Math.round(inA), total:Math.round(tot), s:[where[0], where[where.length-1]]}; } return JSON.stringify(out); })()"""))
    print('holes found', await ev(pg, "JSON.stringify(S.holeSug ? S.holeSug.dets.map(x=>({no:x.no, decal:x.d&&x.d.name, kind:x.open?'opening':(x.h>0?'bump':'recess'), shape:x.fit&&x.fit.shape, size:x.fit&&x.fit.size.map(Math.round), why:x.why})) : [])"))
    print('seam check', await ev(pg, """(()=>{ const x=S.holeSug.dets.find(x=>x.d.name.includes('other')); if(!x||!x.T) return 'no T'; const own=x.d.ctrl;
      const L=own.map(c=>{ const l=tubeLocal(x.T.F,c.p); let da=l.a-x.T.a0; da-=2*Math.PI*Math.round(da/(2*Math.PI)); return [+x.T.u(da).toFixed(1), Math.round(l.s)]; });
      const R=x.fit.ring; const us=R.map(p=>p[0]), ss=R.map(p=>p[1]);
      const T2=x.d._tube, F2=tubeFrame(T2,false); let sl=T2.slices[0]; for (const q of T2.slices) if (Math.abs(q.s+80)<Math.abs(sl.s+80)) sl=q;
      const A=p=>{ const l=tubeLocal(F2,p); return +(((l.a%(2*Math.PI))+2*Math.PI)%(2*Math.PI)/(2*Math.PI)*T2.NA).toFixed(1); };
      const near=own.filter(c=>Math.abs(tubeLocal(F2,c.p).s+80)<15).map(c=>A(c.p));
      const xT = x.T.F===F2 ? 'same frame' : 'other frame';
      const bossCells=(T2.dets||[]).filter(r=>r.some(c=>c[0]<-70&&c[0]>-90)).map(r=>[...new Set(r.map(c=>c[1]))]);
      const tbm=S.decals[0]._tube; const pp=otherSidePlan({kind:'tube', tb:tbm}, {p:S.decals[0].ctrl[0].p, face:S.decals[0].ctrl[0].face}); const Fp=tubeFrame(pp.tb,false);
      const seamAt=pp.seam.filter(q=>Math.abs(tubeLocal(Fp,q.p||q.point).s+80)<10).map(q=>{ const l=tubeLocal(Fp,q.p||q.point); return +(((l.a%(2*Math.PI))+2*Math.PI)%(2*Math.PI)/(2*Math.PI)*T2.NA).toFixed(1); });
      const mainDetsN=(tbm.dets||[]).length, mainCells=(tbm.dets||[]).map(r=>r.length);
      const out2={replanSeamAt:seamAt, mainDetsN, mainCells, ringIdxAngles:[0,9,15,18,21,24,30].map(i=>[i, A(sl.ring[i].p), !!sl.ring[i].det]), outlineAngles:near, xT, bossCells, isMirrorTube: T2.name===null && !!T2.dets};
      return JSON.stringify(out2) + JSON.stringify({ring:{u:[Math.min(...us),Math.max(...us)].map(Math.round), s:[Math.min(...ss),Math.max(...ss)].map(Math.round)}, a0:+x.T.a0.toFixed(2), m:x.T.m, outlineNear:L.filter(p=>p[1]>-130&&p[1]<-30)}); })()"""))
    await ev(pg, "holeSugApply(); 1")
    for i in range(300):
        await pg.wait_for_timeout(500)
        if await ev(pg, "!S.busy && !S.holeSug"): break
    print('why', await ev(pg, """(()=>{ const o=S.decals.find(d=>d.name==='Tube wrap 1 other side'), h=S.decals.find(d=>d.holeOf===o.id); const out={};
      const t=(lbl,c)=>{ try { const r=Core.solveDecal(S.model,c,o.flip,o.seamDir||null); out[lbl]=r.error||('ok '+(r.stretchMax*100).toFixed(1)+'%'); } catch(e){ out[lbl]='EXC '+e.message; } };
      t('noHole', o.ctrl);
      t('hole, fold', Object.assign(o.ctrl.slice(), {holes:[h.ctrl], fold:Math.cos(areaOpt.ang*Math.PI/180)}));
      t('hole, no fold', Object.assign(o.ctrl.slice(), {holes:[h.ctrl]}));
      t('flip, hole, fold', (()=>{ const c=Object.assign(o.ctrl.slice(), {holes:[h.ctrl], fold:Math.cos(areaOpt.ang*Math.PI/180)}); return c; })());
      { const r=Core.solveDecal(S.model,o.ctrl,o.flip,o.seamDir||null); const F2=tubeFrame(o._tube,false), T=S.model.mesh.tri, P=S.model.mesh.pos; const hi=[]; let best=-1,bf=-1;
        for (const [f,v] of r.faceStretch) { if (v>best){best=v;bf=f;} if (v>0.1){ const c2=[0,1,2].map(k=>(P[3*T[3*f]+k]+P[3*T[3*f+1]+k]+P[3*T[3*f+2]+k])/3), l2=tubeLocal(F2,c2); hi.push([Math.round(l2.s), Math.round(((l2.a%(2*Math.PI))+2*Math.PI)%(2*Math.PI)/(2*Math.PI)*36)]); } }
        const c=[0,1,2].map(k=>(P[3*T[3*bf]+k]+P[3*T[3*bf+1]+k]+P[3*T[3*bf+2]+k])/3), l=tubeLocal(F2,c);
        out.worst={stretch:+(best*100).toFixed(1), s:Math.round(l.s), idx:Math.round(((l.a%(2*Math.PI))+2*Math.PI)%(2*Math.PI)/(2*Math.PI)*36), r:+l.m?.toFixed?.(1)};
        hi.sort((x,y)=>x[0]-y[0]); out.over10pct={n:hi.length, first:hi.slice(0,6), last:hi.slice(-6)}; }
      out.flip=o.flip; out.holeCtrl=h.ctrl.length; out.holeArea=h.res&&Math.round(h.res.area);
      return JSON.stringify(out); })()"""))
    print('after holes', await ev(pg, "JSON.stringify(S.decals.map(d=>[d.name, d.holeOf??'', d.res&&(d.res.error||Math.round(d.res.area)), d.res&&+(d.res.stretchMax*100).toFixed(1)]))"))
    print('resolve', await ev(pg, """(()=>{ const o=S.decals.find(d=>d.name==='Tube wrap 1 other side'); const before=+(o.res.stretchMax*100).toFixed(1), kids=S.decals.filter(h=>h.holeOf===o.id).map(h=>[h.name,h.ctrl.length,!!h.hidden]);
      o.stale=false; solveNow(o); const after=o.res.error||+(o.res.stretchMax*100).toFixed(1);
      const c=Object.assign(o.ctrl.slice(), {holes:S.decals.filter(h=>h.holeOf===o.id).map(h=>h.ctrl), fold:0}); const r2=Core.solveDecal(S.model,c,o.flip,o.seamDir||null);
      return JSON.stringify({before, after, kids, direct:r2.error||+(r2.stretchMax*100).toFixed(1), directFaces:r2.insideFaces&&r2.insideFaces.length, resFaces:o.res.insideFaces&&o.res.insideFaces.length}); })()"""))
    print('worst after', await ev(pg, """(()=>{ const o=S.decals.find(d=>d.name==='Tube wrap 1 other side'), r=o.res, F2=tubeFrame(o._tube,false), T=S.model.mesh.tri, P=S.model.mesh.pos, A=S.model.topo.area; const bins={};
      let best=-1,bf=-1; for (const [f,v] of r.faceStretch) { if (!r.insideSet.has(f)) continue; if (v>best){best=v;bf=f;} if (v>0.05){ const c=[0,1,2].map(k=>(P[3*T[3*f]+k]+P[3*T[3*f+1]+k]+P[3*T[3*f+2]+k])/3), l=tubeLocal(F2,c); const b=Math.round(l.s/20)*20; bins[b]=(bins[b]||0)+A[f]; } }
      const c=[0,1,2].map(k=>(P[3*T[3*bf]+k]+P[3*T[3*bf+1]+k]+P[3*T[3*bf+2]+k])/3), l=tubeLocal(F2,c);
      return JSON.stringify({max:+(r.stretchMax*100).toFixed(1), worstInside:+(best*100).toFixed(1), at:[Math.round(l.s), Math.round(((l.a%(2*Math.PI))+2*Math.PI)%(2*Math.PI)/(2*Math.PI)*36)], over5pct_mm2_by_s:Object.fromEntries(Object.entries(bins).map(([k,v])=>[k,Math.round(v)]))}); })()"""))
    await shots(pg, 'post')
    for k, idx in enumerate([10, 14, 6]):
        await ev(pg, """(()=>{ S.showStretch=true; const o=S.decals.find(d=>d.name==='Tube wrap 1 other side'); for (const d of S.decals) updateDecalVisual(d,false); const tb2=o._tube;
          let sl=tb2.slices[0]; for (const q of tb2.slices) if (Math.abs(q.s+196)<Math.abs(sl.s+196)) sl=q; const p=sl.ring[%d].p, c=sl.c, d=[p[0]-c[0],p[1]-c[1],p[2]-c[2]], L=Math.hypot(...d);
          controls.target.set(...c); camera.position.set(c[0]+d[0]/L*230, c[1]+d[1]/L*230, c[2]+d[2]/L*230); camera.up.set(...sl.w); camera.lookAt(controls.target); controls.update(); wake(400); return 1; })()""" % idx)
        await pg.wait_for_timeout(1500); await pg.screenshot(path=f'/tmp/gl/st_{k}.png', clip={'x':200,'y':120,'width':700,'height':600})
asyncio.run(run(f))
