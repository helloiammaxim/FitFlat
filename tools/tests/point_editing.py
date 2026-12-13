import asyncio, sys, json
from h import *
ST = """JSON.stringify((()=>{ const d=S.decals[0], pl=mirrorPlane(); return { n:d.ctrl.length, pts:d.ctrl.map(c=>[+c.p[0].toFixed(2), +(c.p[pl.k]-pl.c).toFixed(2), c.plane?'P':'', ptype(c)]), sel:S.sel&&S.sel.decal===d?[...S.sel.idx]:[], err:d.res?d.res.error||'':'nores', area:d.res&&!d.res.error?+d.res.area.toFixed(0):null }; })())"""
def P(tag, ok, info=''): print(('PASS ' if ok else 'FAIL ') + tag + ('  ' + info if info else ''), flush=True)
async def f(pg):
    await load(pg, '/tmp/gl/sworks.fbx')
    await ev(pg, "axisView(1, 1); 1"); await pg.wait_for_timeout(1200)
    await pg.mouse.move(790, 429)
    for i in range(10): await pg.mouse.wheel(0, -300); await pg.wait_for_timeout(100)
    await pg.wait_for_timeout(1000)
    await pg.click('#modeDraw'); await pg.wait_for_timeout(200); await pg.click('[data-shape="rect"]'); await pg.wait_for_timeout(200)
    async def drag(a, b, mods=None, steps=10):
        if mods: await pg.keyboard.down(mods)
        await pg.mouse.move(*a); await pg.mouse.down()
        for t in range(1, steps+1): await pg.mouse.move(a[0]+(b[0]-a[0])*t/steps, a[1]+(b[1]-a[1])*t/steps); await pg.wait_for_timeout(30)
        await pg.mouse.up()
        if mods: await pg.keyboard.up(mods)
        await pg.wait_for_timeout(1800)
    await drag((250,380),(850,520))
    await pg.click('#modeEdit'); await pg.wait_for_timeout(500)
    s0 = json.loads(await ev(pg, ST)); print('start', s0)
    scr = lambda i: ev(pg, f"JSON.stringify((()=>{{ const c=S.decals[0].ctrl[{i}]; const s=screenOf(offsetPt(c.p,c.face,ptOff())); return [s.x, s.y]; }})())")
    # 1 select + drag a free (off-centre) point
    i = next(k for k,c in enumerate(s0['pts']) if c[2] != 'P')
    x, y = json.loads(await scr(i))
    await pg.mouse.click(x, y); await pg.wait_for_timeout(400)
    s1 = json.loads(await ev(pg, ST)); P('click selects point', s1['sel'] == [i], str(s1['sel']))
    await drag((x, y), (x + 60, y + 15)); s2 = json.loads(await ev(pg, ST))
    moved = s2['pts'][i][0] != s1['pts'][i][0]; others = all(s2['pts'][k] == s1['pts'][k] for k in range(len(s1['pts'])) if k != i)
    P('drag moves that point only', moved and others and s2['n'] == s1['n'], f"{s1['pts'][i]} -> {s2['pts'][i]}")
    nx, ny = json.loads(await scr(i)); P('point lands under the mouse', abs(nx - (x+60)) < 6 and abs(ny - (y+15)) < 6, f"{nx:.0f},{ny:.0f} vs {x+60:.0f},{y+15:.0f}")
    P('still unwraps', s2['err'] == '', s2['err'])
    # 2 drag a centre-line point along: stays on the line
    j = next(k for k,c in enumerate(s2['pts']) if c[2] == 'P')
    x, y = json.loads(await scr(j)); await pg.mouse.click(x, y); await pg.wait_for_timeout(300)
    await drag((x, y), (x - 50, y + 25)); s3 = json.loads(await ev(pg, ST))
    P('centre-line point stays on the centre line', s3['pts'][j][2] == 'P' and abs(s3['pts'][j][1]) < 0.05, str(s3['pts'][j]))
    P('...and moves along it', abs(s3['pts'][j][0] - s2['pts'][j][0]) > 1, f"{s2['pts'][j][0]} -> {s3['pts'][j][0]}")
    # 3 ctrl-click the outline between two free points to add one
    a, b = [k for k,c in enumerate(s3['pts']) if c[2] != 'P'][:2]
    (ax, ay), (bx, by) = json.loads(await scr(a)), json.loads(await scr(b))
    mx, my = (ax+bx)/2, (ay+by)/2
    await pg.keyboard.down('Control'); await pg.mouse.click(mx, my); await pg.keyboard.up('Control'); await pg.wait_for_timeout(1500)
    s4 = json.loads(await ev(pg, ST)); P('ctrl-click on the outline adds a point', s4['n'] == s3['n'] + 1, f"{s3['n']} -> {s4['n']}")
    # 4 alt-click a point to delete it
    x, y = json.loads(await scr(a))
    await pg.keyboard.down('Alt'); await pg.mouse.click(x, y); await pg.keyboard.up('Alt'); await pg.wait_for_timeout(1500)
    s5 = json.loads(await ev(pg, ST)); P('alt-click deletes a point', s5['n'] == s4['n'] - 1, f"{s4['n']} -> {s5['n']}")
    # 5 smooth point: handles where drawn; dragging one keeps the point and the other in line
    k = next(q for q,c in enumerate(s5['pts']) if c[2] != 'P')
    x, y = json.loads(await scr(k)); await pg.mouse.click(x, y); await pg.wait_for_timeout(300)
    await pg.click('#ptType [data-t="smooth"]'); await pg.wait_for_timeout(1200)
    h = json.loads(await ev(pg, "JSON.stringify((()=>{ const sh=selHandles(); if(!sh) return null; const k=ptOff(); const o=screenOf(liftBy(sh.hout, sh.c.face, k)), i=screenOf(liftBy(sh.hin, sh.c.face, k)), p=screenOf(offsetPt(sh.c.p, sh.c.face, k)); return {o:[o.x,o.y], i:[i.x,i.y], p:[p.x,p.y], hp:sh.c.p}; })())"))
    P('smooth point shows handles', h is not None)
    if h:
        hit = json.loads(await ev(pg, f"JSON.stringify((r=>r&&{{kind:r.kind,index:r.index}})(hitHandle({h['o'][0]}, {h['o'][1]})))"))
        P('handle end is clickable where drawn', hit and hit.get('kind') == 'out', str(hit))
        await drag(tuple(h['o']), (h['o'][0] + 40, h['o'][1] - 30))
        h2 = json.loads(await ev(pg, "JSON.stringify((()=>{ const sh=selHandles(); const v=(a,b)=>[0,1,2].map(q=>a[q]-b[q]); const a=v(sh.hout,sh.c.p), b=v(sh.hin,sh.c.p); const la=Math.hypot(...a), lb=Math.hypot(...b); const cos=(a[0]*b[0]+a[1]*b[1]+a[2]*b[2])/(la*lb); return {p:sh.c.p, cos}; })())"))
        P('dragging a handle leaves the point where it is', all(abs(h2['p'][q] - h['hp'][q]) < 1e-6 for q in range(3)))
        P('smooth: the two handles stay in line', h2['cos'] < -0.99, f"cos {h2['cos']:.3f}")
        hit2 = json.loads(await ev(pg, f"JSON.stringify((r=>r&&{{kind:r.kind,index:r.index}})(hitHandle({h['o'][0]+40}, {h['o'][1]-30})))"))
        P('handle ends up under the mouse', hit2 and hit2.get('kind') == 'out', str(hit2))
    # 6 undo
    HO = "JSON.stringify((()=>{ const c=S.decals[0].ctrl[%d]; return c.hout? c.hout.map(v=>+v.toFixed(3)) : null; })())" % k
    hb = await ev(pg, HO)
    await pg.keyboard.press('Control+z'); await pg.wait_for_timeout(1200)
    ha = await ev(pg, HO); P('undo takes a handle drag back', ha != hb and ha != 'null', f"{hb} -> {ha}")
    # undo a point drag too
    sA = json.loads(await ev(pg, ST)); q = next(z for z,c in enumerate(sA['pts']) if c[2] != 'P' and z != k)
    x, y = json.loads(await scr(q)); await pg.mouse.click(x, y); await pg.wait_for_timeout(300)
    await drag((x, y), (x + 40, y)); sB = json.loads(await ev(pg, ST))
    await pg.keyboard.press('Control+z'); await pg.wait_for_timeout(1200); sC = json.loads(await ev(pg, ST))
    P('undo takes a point drag back', sB['pts'][q] != sA['pts'][q] and sC['pts'][q] == sA['pts'][q], f"{sA['pts'][q]} -> {sB['pts'][q]} -> {sC['pts'][q]}")
    await pg.keyboard.press('Control+Shift+z'); await pg.wait_for_timeout(1200); sD = json.loads(await ev(pg, ST))
    P('redo puts it back', sD['pts'][q] == sB['pts'][q], f"{sD['pts'][q]}")
    s7 = json.loads(await ev(pg, ST)); P('still unwraps at the end', s7['err'] == '', s7['err'])
asyncio.run(run(f))
