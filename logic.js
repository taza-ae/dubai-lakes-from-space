const series=data.filter(r=>r.site===v.site), r=series.find(x=>x.month===v.date)
view([['Water detected',f(r.water_ha)+' ha'],['No reading',f(r.unknown_ha)+' ha'],['Detected share',pct(r.water_pct)]],
 v.site+' · '+v.date+'. The area mapped as water at least once covers '+f(r.footprint_ha)+' ha. Counting every missing pixel within that footprint as water would give '+pct(r.upper_pct)+'. The table uses satellite classifications. It cannot measure depth.',
 ['Month','Water ha','Unknown ha','Detected share','Share if missing is water'],series.map(x=>[x.month,f(x.water_ha),f(x.unknown_ha),pct(x.water_pct),pct(x.upper_pct)]),r.month)
