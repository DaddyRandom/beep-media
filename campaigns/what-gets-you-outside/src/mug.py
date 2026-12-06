import sys
sys.path.insert(0,"/workspace/BEEP_designs/beeping_campaign_2026-12-05/src"); sys.path.insert(0,"/workspace/BEEP/videos/mugs/src")
from PIL import Image
import numpy as np, build_v2 as bv, mugrender
R="/workspace/BEEP_designs/what_gets_you_outside_2026-12-06/"
bv.SIZE=900; bv.GAP=90
im,right,tb=bv.stacked("light",["COFFEE,","THEN COIL."]); bv.place_badge(im,right,tb,"light")
a=im.crop(im.getbbox()); k=1100/a.width
a=a.resize((1100,round(a.height*k)),Image.LANCZOS)
can=Image.new("RGBA",(2700,1200),(0,0,0,0)); can.alpha_composite(a,((2700-a.width)//2,(1200-a.height)//2))
can.save(R+"mug/w6_coffee_then_coil_mug_2700x1200.png")
wh=Image.new("RGBA",(2700,1200),(255,255,255,255)); wh.alpha_composite(can); wh.convert("RGB").save(R+"mug/w6_coffee_then_coil_mug_2700x1200_on_white.png")
print("art",a.size,"bbox",can.getbbox())
mug,anc=mugrender.render_mug(R+"mug/w6_coffee_then_coil_mug_2700x1200.png",R=230,elev=13,rot=-12,coffee=True)
bgc=np.zeros((900,900,3),np.float32); bgc[:]=(232,229,222)
bgc[620:]=(214,209,200)
out=mugrender.place(bgc,mug,anc,(450,700),230)
Image.fromarray(np.clip(out,0,255).astype(np.uint8)).save(R+"mug/w6_coffee_then_coil_mug_mockup.png")
