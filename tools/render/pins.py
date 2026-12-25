import os;WORK=os.environ.get('ATLAS_WORK','./')
import json,os
from PIL import Image
O=WORK+'anat/out/';A=WORK+'atlas/';pos={}
def clean(n,im):
    if n!='heart': return im
    im=im.convert('RGBA');W,H=im.size;px=im.load()
    for y in range(int(H*.33)):
        for x in range(int(W*(.57 if y<H*.235 else .586)),W): px[x,y]=(0,0,0,0)
    return im
for n in 'nerve nerve2 hear voice lung heart heart2 blood gut kidney horm muscle repro male eye skin bone bone2 immune immune2'.split():
    s='' if os.path.exists(O+f'p_{n}.json') else '_t'
    pos[n]={k:v if not isinstance(v,(float,int)) else v for k,v in json.load(open(O+f'p_{n}{s}.json')).items() if k!='bbox'}
    clean(n,Image.open(O+f'p_{n}{s}.png')).save(A+f'img/{n}.webp',quality=88,method=6) if n!='blood' else Image.open(O+f'p_{n}{s}.png').convert('RGB').save(A+f'img/{n}.webp',quality=84,method=6)
    if s: print('low-res',n)
FIX=dict(nerve2=dict(callosum=(57.5,45.5),cing=(43.8,34),pons=(47.5,66)),heart=dict(lad=(64.6,54.6),lv=(69.5,72.3)),heart2=dict(pap=(66.3,69.9),tricuspid=(43,54.8)),voice=dict(cart=(53.3,49.6),folds=(47.6,55.5)),horm=dict(body=(54.7,50.5)),muscle=dict(masseter=(50.8,32.7)),repro=dict(ovary=(66.2,34.6)),male=dict(testis=(63,77.5)),kidney=dict(artery=(50.4,44.5),vein=(46.2,20)),gut=dict(colon=(55.3,39.5)),skin=dict(corneum=(51,27),fat=(71,82)),bone=dict(trab=(57.7,34.6),cort=(60.8,64),red=(53.8,58.5),yellow=(53.8,69),neck=(46.2,30)))
for n,q in FIX.items(): pos[n].update(q)
open(A+'pins.js','w').write('/* pin positions in % of the plate, written with the renders */\nconst PINPOS='+json.dumps(pos,separators=(',',':'))+';\n')
