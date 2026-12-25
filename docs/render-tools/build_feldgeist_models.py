"""Independent visual component geometry. Requires FreeCAD's Python modules.
All dimensions in mm; PCB x/y coordinates are converted to CAD x/-y.
Models are visual estimates, not mechanical clearance certification.
"""
import math
from pathlib import Path
import FreeCAD as App
import Part
V=App.Vector
repo=Path(__file__).resolve().parents[2]
out=repo/'Kicad'/'Libraries'/'Models'
if not out.parent.exists():out=repo/'Libraries'/'Models'
out.mkdir(parents=True,exist_ok=True)
steel=(.67,.70,.73); pin=(.77,.68,.39); black=(.09,.10,.11); green=(.07,.23,.12); ivory=(.85,.78,.62); gold=(.77,.55,.16); silver=(.82,.83,.83)
def box(x,y,z,w,d,h):
 return Part.makeBox(w,d,h,V(x-w/2,-y-d/2,z))
def cyl(x,y,z,r,h):return Part.makeCylinder(r,h,V(x,-y,z))
def roundbox(x,y,z,w,d,h,r=.1):
 s=box(x,y,z,w,d,h)
 try:
  edges=[e for e in s.Edges if len(e.Vertexes)==2 and abs(e.Vertexes[0].Point.z-e.Vertexes[1].Point.z)>.9*h]
  return s.makeFillet(min(r,w/3,d/3),edges)
 except Exception:return s
def strip(x1,y1,x2,y2,z,w,h):
 l=math.hypot(x2-x1,y2-y1)
 s=Part.makeBox(l,w,h,V(-l/2,-w/2,z))
 s.rotate(V(0,0,0),V(0,0,1),math.degrees(math.atan2(-(y2-y1),x2-x1)))
 s.translate(V((x1+x2)/2,-(y1+y2)/2,0));return s
def capsule_xz(y,depth,w,h,zc):
 # rounded USB-C mouth, long axis X and extrusion in Y
 r=h/2
 a=box(0,y,zc-r,w-2*r,depth,h)
 for x in [-(w/2-r),w/2-r]:
  a=a.fuse(Part.makeCylinder(r,depth,V(x,-y-depth/2,zc),V(0,1,0)))
 return a.removeSplitter()
def export(name,parts):
 print("Exporting",name, flush=True)
 shapes=[s for s,c in parts]
 print("shapes",len(shapes),[(i,s.isValid()) for i,s in enumerate(shapes) if not s.isValid()], flush=True)
 assert all(not s.isNull() and s.isValid() for s in shapes),name
 compound=Part.Compound(shapes); print('compound',compound.isValid(),out,flush=True); compound.exportStep(str(out/(name+'.step'))); print('step exported',flush=True)
 lines=['#VRML V2.0 utf8','# Original independent visualization; dimensions only, not a supplier model.']
 for s,c in parts:
  pts,tris=s.tessellate(.035)
  if not pts or not tris:continue
  # KiCad VRML unit is 2.54 mm. Normals are recomputed by the renderer.
  points=', '.join(f'{p.x/2.54:.6f} {p.y/2.54:.6f} {p.z/2.54:.6f}' for p in pts)
  indices=', '.join(' '.join(map(str,t))+' -1' for t in tris)
  lines.append('Shape { appearance Appearance { material Material { diffuseColor '+' '.join(str(v) for v in c)+' specularColor 0.35 0.35 0.35 shininess 0.55 } } geometry IndexedFaceSet { solid FALSE creaseAngle 0.6 coord Coordinate { point [ '+points+' ] } coordIndex [ '+indices+' ] } }')
 (out/(name+'.wrl')).write_text('\n'.join(lines)+'\n')
 print(name, len(parts), tuple(round(x,3) for x in (Part.Compound(shapes).BoundBox.XLength,Part.Compound(shapes).BoundBox.YLength,Part.Compound(shapes).BoundBox.ZLength)))
def smd_ic(name,w,d,h,rows,pitch,pad_x,lead_len,lead_w):
 a=[(roundbox(0,0,.06,w,d,h-.06,.09),black),(cyl(-w*.32,-d*.36,h,.11,.015),(.62,.63,.63))]
 for side in [-1,1]:
  for i in range(rows):
   y=(i-(rows-1)/2)*pitch
   a.append((box(side*pad_x,y,.02,lead_len,lead_w,.08),steel))
   if pad_x>w/2:a.append((box(side*(w/2+.015),y,.08,.08,lead_w,.13),metalcol))
 export(name,a)
metalcol=steel
# ESP32 module: actual 15.4 x 20.5 mm and 2.4 mm height from Espressif dimension drawing.
print("Starting ESP32 model", flush=True)
a=[(roundbox(0,0,.035,15.4,20.5,.8,.18),green)]
can=roundbox(0,2.1,.835,14.0,13.55,1.565,.25)
a.append((can,steel))
# Shield rim and pin-1 mark; antenna graphic is schematic/illustrative, not functional routing.
a.append((roundbox(0,2.1,2.365,13.65,13.2,.035,.15),(.76,.78,.79)))
a.append((cyl(-5.95,8.35,2.4,.22,.025),black))
# Stylized meander on antenna side, deliberately not a reconstruction of actual RF copper.
pts=[(-6.5,-5.7),(-6.5,-9.0),(-4.3,-9.0),(-4.3,-7.0),(-1.6,-7.0),(-1.6,-9.0),(1.2,-9.0),(1.2,-7.0),(4,-7.0),(4,-9.0),(6.4,-9.0),(6.4,-6.1)]
for u,v in zip(pts,pts[1:]):a.append((strip(*u,*v,.837,.20,.025),(.66,.53,.17)))
for side in [-1,1]:
 for i in range(18):
  y=-4.25+i*.85
  a.append((box(side*7.58,y,.035,.20,.38,.35),gold))
for i in range(17):a.append((box((i-8)*.85,10.05,.035,.38,.28,.35),gold))
export('ESP32-S3-MINI-1',a)
# JAE USB-C: 8.94 x 6.9 x 3.16, front facing local +Y.
outer=capsule_xz(.15,6.9,8.94,3.16,1.58)
inner=capsule_xz(.15,7.2,8.26,2.48,1.58)
shell=outer.cut(inner)
a=[(shell,steel),(roundbox(0,-2.62,.23,7.9,1.16,2.55,.14),black),(roundbox(0,1.0,1.23,6.7,4.7,.58,.21),black)]
for i in range(12):
 x=(i-5.5)*.5
 a.append((box(x,1.65,1.82,.24,2.45,.055),gold))
 a.append((box(x,1.65,1.175,.24,2.45,.055),gold))
# mounting tabs descend below PCB, visible in profile
for x in [-4.02,4.02]:
 for y in [-1.45,2.0]:a.append((box(x,y,-.55,.55,1.0,.90),steel))
export('USB_C_DX07S016JA1R1500',a)
# Hirose 4 pin vertical 6.65 x 3.4 x 4.3
outer=roundbox(1.875,0,0,6.65,3.4,4.3,.14)
void=roundbox(1.875,0,.65,5.75,2.52,4.0,.10)
housing=outer.cut(void)
a=[(housing,ivory)]
for i in range(4):
 x=i*1.25
 a.append((roundbox(x,0,-1.7,.4,.4,5.2,.04),steel))
for side in [-1,1]:
 a.append((roundbox(1.875+side*2.88,-1.0,2.0,.39,.45,1.4,.06),ivory))
export('DF13-04P-1.25DSA',a)
# Alps low-profile slide switch: 5.5 x 2.5 x 0.7 mm body, actuator location approx.
a=[(roundbox(0,0,.03,5.5,2.5,.53,.10),black)]
cover=roundbox(0,0,.51,5.47,2.43,.19,.09).cut(box(0,1.0,.48,2.25,.78,.28))
a.append((cover,steel));a.append((roundbox(0,1.5,.20,1.12,1.30,.42,.09),black))
for x in [-1,0,1]:a.append((box(x,-.78,.015,.43,.80,.10),steel))
for side in [-1,1]:a.append((box(side*3,.675,.02,1.1,.75,.10),steel))
export('SSAJ110100',a)
# XKB right-angle switch. Housing envelope and actuator dimensions approximate, mechanical review pending.
a=[(roundbox(0,0,.10,6.1,3.15,3.7,.16),black),
   (roundbox(0,1.57,.82,2.7,.94,2.55,.12),ivory),
   (roundbox(0,-1.42,.25,5.9,.27,3.3,.08),steel)]
for x in [-2.5,2.5]:a.append((box(x,0,-1.7,.55,.7,2.1),steel))
export('TC-1101DE-B-A',a)
# TS1088 top pushbutton, 3.9 x 3 x 2 mm nominal; actual variant to verify.
a=[(roundbox(0,0,.04,3.9,3,.9,.16),black),(roundbox(0,0,.87,3.75,2.85,.22,.14),steel),(cyl(0,0,1.08,.88,.92),black)]
for x in [-2,2]:a.append((box(x,0,.02,.65,1.2,.12),steel))
export('TS-1088-xR020',a)
# FPC connector housing 13.1 x 5.2 nominal. Interior and actuator approximated.
a=[(roundbox(0,1.48,.05,13.1,5.2,1.40,.10).cut(box(0,3.25,.47,10.95,2.05,.58)),ivory),
   (roundbox(0,3.42,.89,11.50,1.40,.58,.10),black)]
for i in range(15):
 x=(i-7)*.5
 a.append((box(x,-1.10,.02,.22,1.20,.12),gold));a.append((box(x,2.87,.69,.22,1.05,.06),gold))
for x in [-5.1,5.1]:
 a.append((box(x,1.1,.03,2.0,2.8,.11),steel))
export('AFC07-S15ECA-00',a)
# ZillTek MEMS microphone (package dimensions per datasheet; top sound port illustrative).
lid=roundbox(0,0,.12,1.85,2.75,.78,.07).cut(cyl(.17,0,.69,.20,.30))
a=[(roundbox(0,0,.02,1.85,2.75,.13,.06),green),(lid,steel),(cyl(.17,0,.69,.18,.01),black)]
for x in [-.525,.525]:
 for y in [-.965,.965]:a.append((box(x,y,.005,.48,.48,.04),gold))
export('ZTS6117',a)
# Tiny TI protection diode, modeled without generic oversize leads.
a=[(roundbox(0,0,.025,.60,.30,.275,.04),black)]
for x in [-.23,.23]:a.append((box(x,0,.005,.14,.25,.055),steel))
export('ESD441DPLR',a)
smd_ic('BQ25185DLHR',2.2,2,.75,5,.4,1.1,.40,.18)
smd_ic('TPS631000DRLR',1.2,2.1,.6,4,.5,.74,.50,.23)
