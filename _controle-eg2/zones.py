import json,csv,io,os
Z={
'grandes-explorations':{'pont':[(38,24,31,22),(2,22,22,40),(64,0,15,62),(39,51,11,15)],
  'rivage':[(40,15,29,40),(65,38,9,21),(0,48,15,22),(25,45,22,26)]},
'vivant-ecosystemes':{'tente':[(2,61,33,28),(34,63,15,24),(49,55,25,27),(74,63,26,22)],
  'cabane':[(5,63,30,30),(54,55,9,12),(30,3,14,37),(48,66,15,25)],
  'carriere':[(8,30,30,52),(36,55,24,29),(43,30,18,22),(71,46,23,35)],
  'mare':[(2,4,40,50),(59,12,39,40),(68,63,31,26),(19,56,26,32)],
  'etang':[(40,30,23,23),(11,60,23,30),(32,40,8,24),(65,51,22,20)]},
'grande-guerre':{'tranchee':[(22,30,20,43),(41,37,13,37),(54,39,10,23),(64,44,15,22)],
  'usine':[(16,40,23,23),(5,6,23,37),(22,62,17,15),(60,26,25,16)],
  'hopital':[(13,12,16,20),(32,11,25,30),(27,60,40,30),(67,64,22,19)],
  'monument':[(0,48,13,28),(13,58,22,22),(34,61,44,30),(74,61,25,25)]},
'seconde-guerre':{'classe':[(20,10,34,28),(55,10,14,26),(25,43,20,10),(10,57,22,15)],
  'gare':[(0,20,40,62),(61,36,20,25),(69,0,21,36),(56,62,18,12)],
  'epicerie':[(12,59,41,21),(0,0,45,55),(52,65,22,15),(20,79,20,19)],
  'maquis':[(10,58,15,18),(34,61,16,12),(55,66,19,13),(54,17,32,37)]},
'terre-active':{'galerie':[(9,49,22,18),(32,57,24,26),(37,33,10,24),(55,3,9,58)],
  'cartes':[(2,62,31,32),(32,76,24,17),(32,59,15,15),(60,6,39,62)],
  'cratere':[(25,52,26,30),(35,45,42,10),(52,56,30,29),(8,32,13,60)],
  'secours':[(1,11,17,35),(24,15,17,28),(45,18,9,23),(51,42,9,14)]}}
for j,ds in Z.items():
    p=f'immersifs/{j}/assets/data/decors-fx.json'
    raw=open(p,encoding='utf-8').read(); d=json.loads(raw)
    for k,zs in ds.items():
        for z,(x,y,w,h) in zip(d['decors'][k]['zones'],zs): z.update(x=x,y=y,w=w,h=h)
    ind=2 if '\n  "' in raw else None
    open(p,'w',encoding='utf-8',newline='\n').write(json.dumps(d,ensure_ascii=False,indent=ind)+('\n' if raw.endswith('\n') else ''))
    c=f'immersifs/{j}/medias.csv'; rc=open(c,encoding='utf-8',newline='').read(); nl='\r\n' if '\r\n' in rc else '\n'
    rows=list(csv.reader(io.StringIO(rc),delimiter=';'))
    for r in rows:
        k=r[0][6:] if r[0].startswith('decor-') else None
        if k in ds: r[9]='; '.join(f'objet-{i+1} ({x},{y},{w},{h})' for i,(x,y,w,h) in enumerate(ds[k]))
    o=io.StringIO(); csv.writer(o,delimiter=';',lineterminator=nl).writerows(rows); open(c+'.tmp','w',encoding='utf-8',newline='').write(o.getvalue()); os.replace(c+'.tmp',c)
    print(j,'ok')
