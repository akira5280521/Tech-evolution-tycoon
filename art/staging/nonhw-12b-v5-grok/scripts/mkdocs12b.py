"""Writes icon_id_map.json, flags.json and SOURCES.txt for Batch 12B. Run from batch root after QA."""
import json,os,sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0,'scripts')
import specs12b as S
NODE={'01-groundwood-pulping':('Groundwood pulping','1844'),'02-paper-machine':('Continuous paper machine','1799'),
'03-difference-engine':('Difference Engine design','1822'),'04-analytical-engine':('Analytical Engine design','1837'),
'05-boolean-algebra':('Boolean algebra','1854'),'06-electric-tabulator':('Electric tabulator','1890'),
'07-telegraph-line':('Electric telegraph line','1844'),'08-glass-blowing-machine':('Automatic glass-blowing machine','1903'),
'09-incandescent-lamp':('Incandescent lamp','1879'),'10-thermionic-emission':('Thermionic emission','1883'),
'11-diode-valve':('Two-electrode valve','1904'),'12-triode':('Triode amplifier','1906'),
'13-computable-numbers':('On Computable Numbers','1936'),'14-electronic-computer':('General-purpose electronic computer','1946'),
'15-point-contact-transistor':('Point-contact transistor','1947'),'16-zone-refining':('Zone refining','1951'),
'17-silicon-transistor':('Silicon transistor','1954'),'18-planar-process':('Planar process','1959'),
'19-integrated-circuit':('Integrated circuit','1958'),'20-moores-law':("Moore's Law",'1965'),
'21-packet-network':('Packet-switched network','1969'),'22-microprocessor':('Single-chip microprocessor','1971'),
'23-gui':('Graphical user interface','1973'),'24-home-computer-kit':('Home computer kit','1975'),
'25-3d-accelerator':('Consumer 3D accelerator','1996'),'26-programmable-shaders':('Programmable shaders','2001'),
'27-rgb-leds':('Addressable RGB LEDs','c. 2013'),'28-shors-algorithm':("Shor's algorithm",'1994'),
'29-superconducting-qubit':('Superconducting qubit','1999'),'30-quantum-advantage':('Quantum advantage claim','2019')}
m={}
for k in S.ORDER:
    m[k]={'node':int(k[:2]),'name':NODE[k][0],'year':NODE[k][1],'file':f'icons_v5/{k}_v5sotn.png','target':f'public/icons/tech/{k}.png',
          'current_png':f'public/icons/tech/{k}.png','current_svg_placeholder':f'public/icons/tech/placeholder/{k}.svg','size':128,
          'used_in_src':False,'source_of_order':'docs/art/tech-tree/icons.mjs ICONS[] (= node list, a.py/b.py/c.py n01..n30)'}
json.dump(m,open('icon_id_map.json','w'),indent=1)
F={
'01-groundwood-pulping':['INFERRED','Keller/Voelter grinder drawn from period engravings description; no clean flat photo found (Commons hits were scanned books)'],
'02-paper-machine':['INFERRED','Fourdrinier drawn as a side elevation of the parts chain (headbox, wire, press rolls, dryers, reel); photo is a later mill machine'],
'03-difference-engine':['PHOTO-CHECKED','Difference Engine No. 2 (Science Museum build) wheel columns; simplified to 3 columns x 7 wheels; no digits on wheels'],
'04-analytical-engine':['INFERRED','Plan view of the mill (ring of wheel columns round the centre gear) plus an operation-card chain; Babbage trial piece photo is 3/4, layout simplified'],
'05-boolean-algebra':['SYMBOLIC','Boole 1854 has no device; drawn as an AND circuit (two knife switches in series lighting a lamp). Alternative: Jevons logic piano (1869)'],
'06-electric-tabulator':['PHOTO-CHECKED','Hollerith 1890 tabulator (CHM): dial counter panel, card press, sorting box; dial faces have hands only, no numerals'],
'07-telegraph-line':['INFERRED','Pole + crossarm + glass insulators + Morse key and sounder; 1844 Washington-Baltimore line used poles but insulators are later-style glass'],
'08-glass-blowing-machine':['INFERRED','Owens machine is a large rotary; icon shows one press-and-blow head with split mould and glowing bottle. Key-light WARN (emissive bottle)'],
'09-incandescent-lamp':['INFERRED','Edison 1879 carbon-loop lamp, exhaust tip, screw base; drawn lit (warm glass). Photo search returned no hit; based on known Edison lamp form'],
'10-thermionic-emission':['PHOTO-CHECKED','Edison effect bulb (filament + plate) with a galvanometer beside it; galvanometer is generic'],
'11-diode-valve':['PHOTO-CHECKED','Fleming valve 1904 (top hit was a Marconi valve receiver box, second hit a group of Fleming valves): round bulb, cylindrical anode, filament; base simplified to two pins'],
'12-triode':['PHOTO-CHECKED','De Forest Audion (RJ5 detector): tubular bulb, plate, zigzag grid, filament, top lead'],
'13-computable-numbers':['SYMBOLIC','No physical machine in 1936; drawn as a Turing-machine tape (marked/blank cells, no digits) under a read/write head with spools'],
'14-electronic-computer':['PHOTO-CHECKED','ENIAC panels: black units with neon lamp grids, plug sockets, cables and a function-table knob row'],
'15-point-contact-transistor':['PHOTO-CHECKED','1947 Bell Labs replica: germanium slab, plastic wedge with gold foil tip, spring; posts simplified'],
'16-zone-refining':['PHOTO-CHECKED','Pfann multi-pass horizontal apparatus (the 1961 Commons photo is a vertical rig; Bell Labs 1954 hit not viewed): tube, boat, 3 heater rings, 3 molten zones. Possible look-alike with 12A germanium (single zone) - Andrew call'],
'17-silicon-transistor':['INFERRED','TI 1954 grown-junction silicon: n-p-n bar on three posts under a glass cap; Commons search found no photo of the device (PDF hits only)'],
'18-planar-process':['INFERRED','Hoerni planar transistor die top view (concentric base/emitter diffusions, aluminium pads, bond wires) from the well-known Fairchild 2N1613 die photo; Commons search returned no matching photo'],
'19-integrated-circuit':['INFERRED','Kilby 1958 first IC (Commons hit was a text diagram, no photo viewed): germanium bar on a glass slide, black wax, gold flying wires (no "IC" text, unlike the current PNG)'],
'20-moores-law':['SYMBOLIC','Observation, not a device: log-grid graph paper with a rising line whose data points are ever-larger chip squares; no axis numbers'],
'21-packet-network':['PHOTO-CHECKED','ARPANET IMP (Honeywell DDP-516, "first router" photo shows a lighter cream-grey cabinet than drawn): grey ruggedized cabinet, lifting eyes, lamp/toggle panel, cable to a second node'],
'22-microprocessor':['PHOTO-CHECKED','4004-style die in its ceramic cavity with abstract function blocks and bond pads; no die markings'],
'23-gui':['PHOTO-CHECKED','Xerox Alto: portrait display with overlapping windows and an arrow pointer, keyboard strip, mouse'],
'24-home-computer-kit':['PHOTO-CHECKED','Altair 8800 front panel (photo: dark panel in a blue frame): blue frame, dark panel, red LED rows, toggle rows; no panel lettering'],
'25-3d-accelerator':['PHOTO-CHECKED','3dfx Voodoo Graphics (PCI, no fan, two chips, memory, VGA ports, bracket LEFT). Similar to the v-voodoo Graphics icon by subject'],
'26-programmable-shaders':['SYMBOLIC','Shaders are software; drawn as a 2001-era CRT showing a lit sphere on a checker floor. Sphere shading is subtle at 64 px - Andrew call (alt: GeForce 3 card)'],
'27-rgb-leds':['PHOTO-CHECKED','WS2812B strip: reel plus strip with 5050 packages lit red/amber/green/cyan/blue and copper cut pads. Key-light WARN (dark reel left)'],
'28-shors-algorithm':['SYMBOLIC','Quantum circuit on a dark slate: 4 qubit wires, gate blocks, modular-exponentiation and inverse-QFT blocks, meter dials; no letters or digits'],
'29-superconducting-qubit':['INFERRED','Cooper-pair-box era chip in a gold-plated sample box with 2 SMA ports (top-down); NEC 1999 chip layout simplified'],
'30-quantum-advantage':['PHOTO-CHECKED','Google Sycamore chip render: lattice of cross-shaped qubits on a chip ; the gold frame and coax-port ring are INFERRED (render shows the bare chip); lattice simplified to 6 rows'],
}

F.update({
'05-boolean-algebra':['PHOTO-CHECKED','Jevons logic piano (1866-69), front elevation: tall mahogany cabinet, figured upper panel, knob rail, four rows of ivory letter tiles (drawn blank, no letters), sliding board and ivory keyboard shelf. Checked against Commons File:William Stanley Jevons Logic Piano.jpg and ...Piano keys.jpg (Dec 13). Andrew call Dec 13: Jevons piano replaces the AND-switch circuit; SYMBOLIC flag removed. Keys exaggerated to fit; key count not exact'],
'09-incandescent-lamp':['INFERRED','Edison 1879 carbon-loop lamp, exhaust tip, screw base; drawn lit (warm glass). Photo search returned no hit; based on known Edison lamp form. Scaled up Dec 13 (bulb 60 px wide) to match the old PNG weight'],
'15-point-contact-transistor':['PHOTO-CHECKED','1947 Bell Labs replica: germanium slab, plastic wedge with gold foil tip, spring; posts simplified. Scaled up Dec 13 (wedge, slab, 3 px spring) to match the old PNG weight'],
'19-integrated-circuit':['INFERRED','Kilby 1958 first IC (Commons hit was a text diagram, no photo viewed): germanium bar on a glass slide, black wax, gold flying wires (no "IC" text, unlike the current PNG). Scaled up Dec 13 (slide 88 px, bar 64 px, 2 px wires, 9 px pads)'],
'26-programmable-shaders':['SYMBOLIC','Shaders are software, so this stays a symbol: the standard shader test object, one big per-pixel-lit sphere (5-step Bayer ramp, specular nub, cool bounce rim) on a checker floor with a contact shadow. Andrew call Dec 13: bigger shaded sphere for 64 px impact; the 2001 CRT is removed (sphere 74 px wide)'],
'28-shors-algorithm':['INFERRED','2001 IBM Almaden 7-spin NMR quantum computer that factored 15 (Vandersypen et al.): NMR sample tube with green cap, ivory spinner turbine, amber liquid holding seven spin atoms (5 cyan = fluorine, 2 gold = carbon) with bonds, rising from the magnet dewar. Photo check: no Commons photo of the IBM setup exists (the Vandersypen query returned only a PDF), so the tube form follows Commons File:NMR sample.JPG (generic NMR tube, cap, thin glass) and the lab-dewar layout is INFERRED; tube width exaggerated (real 5 mm x 178 mm). Andrew call Dec 13: tube replaces the quantum-circuit slate; SYMBOLIC flag removed. No letters or digits'],
'30-quantum-advantage':['PHOTO-CHECKED','Google Sycamore chip render: lattice of cross-shaped qubits on a chip; the gold frame and coax-port ring are INFERRED (render shows the bare chip); lattice simplified to 4x4 big crosses with couplers (was 6 rows). Scaled up Dec 13 to match the old PNG weight'],
})
for _k,_t in (('16-zone-refining',' LOOK-ALIKE KEPT AS DRAWN (Andrew call Dec 13): reads close to 12A germanium (zone-refining tube); this one has three heater rings + molten zones and a carriage, germanium has a single RF coil'),
 ('22-microprocessor',' LOOK-ALIKE KEPT AS DRAWN (Andrew call Dec 13): reads close to the cpu icon (die in a package); this one is the 4004-style bare die in a ceramic cavity with bond wires'),
 ('25-3d-accelerator',' LOOK-ALIKE KEPT AS DRAWN (Andrew call Dec 13): reads close to the v-voodoo Graphics icon; this one is the 1996 PCI Voodoo Graphics with two big chips and no fan')):
    F[_k][1]+=_t
fl={k:{'status':F[k][0],'note':F[k][1]} for k in S.ORDER}
json.dump(fl,open('flags.json','w'),indent=1)
P=json.load(open('var/photos.json'))

P['05']={'q':'Jevons logic piano','hits':[['x','https://commons.wikimedia.org/wiki/File:William_Stanley_Jevons_Logic_Piano.jpg'],['x','https://commons.wikimedia.org/wiki/File:William_Stanley_Jevons_Logic_Piano_keys.jpg']]}
P['28']={'q':'NMR sample tube (2001 IBM NMR quantum computer; no IBM photo on Commons)','hits':[['x','https://commons.wikimedia.org/wiki/File:NMR_sample.JPG'],['x','https://commons.wikimedia.org/wiki/File:Solutions_of_organic_substances_for_NMR_analysis.jpg']]}
with open('SOURCES.txt','w') as f:
    f.write('Batch 12B photo check (Wikimedia Commons API search, Dec 13 2026). Reference only: no photo pixels copied.\n')
    f.write('Status per icon is in flags.json (PHOTO-CHECKED = first hit viewed on a thumbnail sheet after drawing and the subject matches, INFERRED = no usable flat photo, SYMBOLIC = abstract idea).\n\n')
    for k in S.ORDER:
        n=k[:2]; v=P.get(n,{})
        f.write(f'{k}  [{fl[k]["status"]}]  query: "{v.get("q","")}"\n')
        for t,u in (v.get('hits') or [])[:3]: f.write(f'   {u}\n')
        if not v.get('hits'): f.write('   (no Commons hit)\n')
print(len(m),len(fl))
