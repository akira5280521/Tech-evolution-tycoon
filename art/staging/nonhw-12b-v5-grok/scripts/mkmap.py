import json,os,sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0,'scripts')
import specs12a as S
src={'materials':'src/lib/gameConfig.js (BUSINESSES[].icon)','eras':'src/lib/gameConfig.js (BUSINESSES[].icon)'}
m={}
for k in S.ORDER[:19]: m[k]={'group':'materials','file':f'icons_v5/{k}_v5sotn.png','target':f'public/icons/{k}.png','current_file':f'public/icons/{k}.png','size':128}
m['placeholder-era']={'group':'materials','file':'icons_v5/placeholder-era_v5sotn.png','target':'PROPOSED public/icons/placeholder-era.png (current fallback is public/icons/placeholder-era.svg; wiring needs src/lib/iconFallback.js, src/components/ui/image.jsx, tests/unit/content.test.js, tests/e2e/museum.spec.js path changes) - Andrew decides','current_file':'public/icons/placeholder-era.svg','size':128}
for k in ['servers','bench','mine','cluster']: m[k]={'group':'facilities','file':f'icons_v5/{k}_v5sotn.png','target':f'public/icons/facilities/{k}.png','current_file':f'public/icons/facilities/{k}.png','size':128}
m['rigs']={'group':'facilities','file':'icons_v5/rigs_v5sotn.png','target':'public/icons/facilities/rigs.png','current_file':'public/icons/facilities/rigs.png','size':128}
m['museum']={'group':'facilities','file':'icons_v5/museum_v5sotn.png','target':'public/icons/facilities/museum.png (current is 16x16 and test-locked at 16; orphan in src) - Andrew decides','current_file':'public/icons/facilities/museum.png','size':128}
m['museum-32']={'group':'facilities','file':'icons_v5/museum-32_v5sotn.png','target':'public/icons/facilities/museum-32.png','current_file':'public/icons/facilities/museum-32.png','size':32}
for k in S.ORDER[26:]: m[k]={'group':'eras','file':f'icons_v5/{k}_v5sotn.png','target':f'public/icons/eras/{k}.png','current_file':f'public/icons/eras/{k}.png','size':128}
json.dump(m,open('icon_id_map.json','w'),indent=1); print(len(m))
