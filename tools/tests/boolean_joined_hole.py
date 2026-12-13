import asyncio, json, sys
from h import *
_src=open('/tmp/gl/bmulti.py').read().split('def chk')[0]
_src='\n'.join(l for l in _src.split('\n') if not l.startswith('sel =') and not l.startswith('from h'))
exec(_src)
async def f(pg):
    await load(pg, '/tmp/gl/sworks.fbx'); await ev(pg, "try{localStorage.setItem('decal-studio-boolkeep','apply')}catch(e){}; 1")
    print(await ev(pg, """(()=>{ const h=pickAt(750,358); const p=areaPlan({face:h.face, p:h.p}); const F=tubeFrame(p.tb,false), pl=mirrorPlane();
      const sm=(F[0].s+F[F.length-1].s)/2; let top=null; const cy=tubeAtS(F,sm).c[1];
      for (let a=0;a<6.283;a+=0.01){ const q=tubeWorld(F,sm,a); if(!q) continue; const z=q.point[pl.k]-pl.c; if(q.point[1]>cy && (!top||Math.abs(z)<top.z)) top={a,z:Math.abs(z)}; }
      const mk=(s0,s1,a0,a1,name,col)=>{ const pts=[[s0,a0],[s1,a0],[s1,a1],[s0,a1]].map(([s,a])=>{ const q=tubeWorld(F,s,a); return {p:q.point, face:q.face, type:'corner'}; });
        S.mirrorDefault=true; const d={id:S.nextId++, name, color:col, ctrl:pts, closed:true, flip:false, mirror:false, side:0, res:null, twin:null, obj:[]}; S.decals.push(d); mirrorNewDecal(d); solveNow(d); return d; };
      const A=mk(sm-40,sm+40,top.a-1.0,top.a+1.0,'Main','#E5007E'); const B=mk(sm-15,sm+15,top.a+0.35,top.a+0.75,'Small','#0A84FF');
      return JSON.stringify({A:[!!A.mirror, !!A.mergedMap, A.res&&Math.round(A.res.area)], B:[!!B.mirror, !!B.mergedMap, B.res&&Math.round(B.res.area), B.twin&&B.twin.res&&Math.round(B.twin.res.area)]}); })()"""))
    m, n, h = await op(pg, 'difference', 'Main', ['Small']); print('subtract:', m, n, h[:60])
    print(await ev(pg, """(()=>{ const A=S.decals.find(d=>d.name==='Main'&&!d.partOf&&!d.holeOf); const hs=S.decals.filter(h=>h.holeOf===A.id);
      const ra=r=>{ let t=0; for(let i=0;i<r.length;i++){const p=r[i],q=r[(i+1)%r.length]; t+=p[0]*q[1]-q[0]*p[1];} return Math.abs(t/2); };
      const pc=solvedPieces().filter(p=>p.decal===A); return JSON.stringify({joined:!!A.mergedMap, holes:hs.map(h=>[h.name, !!h.mirror, !!h.mergedMap, h.res&&Math.round(h.res.area), h.twin&&h.twin.res&&Math.round(h.twin.res.area)]), pieces:pc.map(p=>[p.id, Math.round(ra(p.poly)), (p.holes||[]).map(r=>Math.round(ra(r)))])}); })()"""))
    print('fill area on the model:', await ev(pg, "(()=>{ const A=S.decals.find(d=>d.name==='Main'&&!d.partOf&&!d.holeOf); let t=0, n=0; for (const o of A.obj) { const g=o.geometry; if (!o.isMesh || !g || !g.attributes.position || o.isLine2 || o.type==='Line2') continue; const P=g.attributes.position.array; if (P.length%9) continue; n++; for (let i=0;i<P.length;i+=9){ const a=[P[i+3]-P[i],P[i+4]-P[i+1],P[i+5]-P[i+2]], b=[P[i+6]-P[i],P[i+7]-P[i+1],P[i+8]-P[i+2]]; t+=Math.hypot(a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])/2; } } return Math.round(t)+' mm² in '+n+' mesh(es); surface without holes: '+Math.round(A.res.area3d||0); })()"))
    # look from above at the top of the tube: both holes should be empty
    await ev(pg, "(()=>{ setActive(null); const A=S.decals.find(d=>d.name==='Main'&&!d.partOf&&!d.holeOf); const sm=A.res.samples; const c=[0,1,2].map(k=>sm.reduce((t,q)=>t+q.point[k],0)/sm.length); const t=new THREE.Vector3(...c); controls.target.copy(t); camera.position.set(t.x, t.y+160, t.z+0.01); camera.up.set(1,0,0); camera.lookAt(t); controls.update(); wake(400); return 1; })()")
    await pg.wait_for_timeout(2000); await pg.screenshot(path='/tmp/gl/bjoin.png', clip={'x':250,'y':150,'width':700,'height':520})
    for sd in (1, -1):
        await ev(pg, "(()=>{ const pl=mirrorPlane(); const A=S.decals.find(d=>d.name==='Main'&&!d.partOf&&!d.holeOf); const sm=A.res.samples; const c=[0,1,2].map(k=>sm.reduce((t,q)=>t+q.point[k],0)/sm.length); const t=new THREE.Vector3(...c); controls.target.copy(t); const p=c.slice(); p[pl.k]+=%d*110; p[1]+=60; camera.position.set(...p); camera.up.set(0,1,0); camera.lookAt(t); controls.update(); wake(400); return 1; })()" % sd)
        await pg.wait_for_timeout(2000); await pg.screenshot(path=f'/tmp/gl/bjoin_{sd}.png', clip={'x':250,'y':150,'width':700,'height':520})
asyncio.run(run(f))
