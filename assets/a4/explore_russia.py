"""Explore GeoNames RU.zip and save a reproducible settlement extract.
Source: https://download.geonames.org/export/dump/RU.zip (CC BY 4.0).
Schema: https://download.geonames.org/export/dump/readme.txt
"""
import csv, zipfile, math, collections, json, statistics
from pathlib import Path
archive=Path(__file__).with_name('RU.zip')
classes=collections.Counter()
feature_codes=collections.Counter()
bands=collections.defaultdict(lambda:[0,0,0])
count=0; missing_population=0; records=[]
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None, 'GeoNames archive checksum failed'
    with z.open('RU.txt') as file:
        for line in file:
            fields=line.decode('utf-8').rstrip('\r\n').split('\t')
            assert len(fields)==19, len(fields)
            count+=1
            classes[fields[6]]+=1
            if fields[6]!='P' or fields[8]!='RU': continue
            feature_codes[fields[7]]+=1
            lat,lon=map(float,fields[4:6])
            pop=int(fields[14]) if fields[14] else 0
            band=int(lat//5)*5
            bands[band][0]+=1
            if pop<=0: missing_population+=1
            else: bands[band][1]+=1
            if pop<1000: continue
            bands[band][2]+=1
            distortion=1/math.cos(math.radians(lat))**2
            records.append({'geonameid':fields[0], 'name':fields[1], 'ascii_name':fields[2], 'latitude':lat, 'longitude':lon, 'feature_code':fields[7], 'admin1_code':fields[10], 'population':pop, 'mercator_area_scale':round(distortion,3)})
assert len({r['geonameid'] for r in records})==len(records)
records.sort(key=lambda r:-r['population'])
with open('russia_settlements_1000plus.csv','w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(records[0]));w.writeheader();w.writerows(records)
summary={'total_ru_dump_records':count,'feature_class_counts':dict(classes),'populated_place_codes':dict(feature_codes),'populated_place_count':sum(feature_codes.values()),'populated_place_pop_zero_or_missing':missing_population,'mapped_records_population_1000plus':len(records),'latitude_range_selected':[min(r['latitude'] for r in records),max(r['latitude'] for r in records)],'latitude_bands':{f'{b}–{b+5}°N':{'class_P':v[0],'positive_population':v[1],'population_1000plus':v[2]} for b,v in sorted(bands.items())},'median_area_scale_selected':statistics.median(r['mercator_area_scale'] for r in records),'maximum_area_scale_selected':max(records,key=lambda r:r['mercator_area_scale']),'largest_5':records[:5]}
Path('russia_exploration_summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(summary,ensure_ascii=False,indent=2))
