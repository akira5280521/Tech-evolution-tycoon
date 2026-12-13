import json,os,sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0,'scripts')
import specs12a as S
src={'materials':'src/lib/gameConfig.js (BUSINESSES[].icon)','eras':'src/lib/gameConfig.js (BUSINESSES[].icon)'}
m={}
for k in S.ORDER[:14]: m[k]={'group':'materials','file':f'icons_v5/{k}_v5sotn.png','target':f'public/icons/{k}.png','current_file':f'public/icons/{k}.png','size':128}
m['placeholder-era']={'group':'materials','file':'icons_v5/placeholder-era_v5sotn.png','target':'public/icons/placeholder-era.png (NEW; PENDING WIRING: replaces public/icons/placeholder-era.svg in src/lib/iconFallback.js:5, src/components/ui/image.jsx:12, tests/e2e/museum.spec.js:142, tests/unit/content.test.js:70) - approved by Andrew Dec 13, wire later','current_file':'public/icons/placeholder-era.svg','size':128}
for k in ['servers','bench','mine','cluster','rigs']: m[k]={'group':'facilities','file':f'icons_v5/{k}_v5sotn.png','target':f'public/icons/facilities/{k}.png','current_file':f'public/icons/facilities/{k}.png','size':128}
m['museum-32']={'group':'facilities','file':'icons_v5/museum-32_v5sotn.png','target':'public/icons/facilities/museum-32.png (native 32x32 badge, kept per Andrew Dec 13)','current_file':'public/icons/facilities/museum-32.png','size':32}
for k in S.ORDER[20:]: m[k]={'group':'eras','file':f'icons_v5/{k}_v5sotn.png','target':f'public/icons/eras/{k}.png','current_file':f'public/icons/eras/{k}.png','size':128}
m['_originals_kept']={'note':'original kept by Andrew, Dec 13 - NOT staged, existing public/icons files stay','ids':['timber','paper','filament','tubes','cpu']}
m['_pending_wiring']=[
 {'id':'museum','action':'DELETE public/icons/facilities/museum.png (16x16, unused in src) and its 2 test lines (tests/unit/content.test.js, tests/unit/shrinkIcons.test.js) when public/ is wired LATER. No 128 replacement staged.'},
 {'id':'placeholder-era','action':'Wire icons_v5/placeholder-era_v5sotn.png as public/icons/placeholder-era.png in place of placeholder-era.svg: src/lib/iconFallback.js:5, src/components/ui/image.jsx:12, tests/e2e/museum.spec.js:142, tests/unit/content.test.js:70.'}]
json.dump(m,open('icon_id_map.json','w'),indent=1); print(len(m)-2)
