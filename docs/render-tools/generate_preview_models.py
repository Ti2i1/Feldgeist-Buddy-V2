"""Prepare render copy using official KiCad models and project-created VRML.
Use KICAD_MODEL_DIR environment variable for official KiCad package 3D directory.
"""
import os,re,pathlib,shutil
repo=pathlib.Path(__file__).resolve().parents[2]
kicad=repo/'Kicad' if (repo/'Kicad').exists() else repo
root=repo/'preview-render';root.mkdir(parents=True,exist_ok=True)
src=(kicad/'Mgb/Mgb.kicad_pcb').read_text()
official=pathlib.Path(os.environ.get('KICAD_MODEL_DIR','/usr/share/kicad/3dmodels')).resolve()
custom=(kicad/'Libraries/Models').resolve()
# Change model paths only in temporary render board.
def resolve(m):
 p=m[1]
 if p.startswith('${KIPRJMOD}/../Libraries/Models/'):
  t=custom/p.split('/')[-1]
 elif p.startswith('${KICAD10_3DMODEL_DIR}/'):
  t=official/p.split('/',1)[1]
 else:raise ValueError('Unexpected model path: '+p)
 if not t.exists():raise FileNotFoundError(t)
 return '(model "'+str(t)+'"'
src=re.sub(r'\(model "([^"]+)"',resolve,src)
(root/'Mgb_render.kicad_pcb').write_text(src)
print(root/'Mgb_render.kicad_pcb')
