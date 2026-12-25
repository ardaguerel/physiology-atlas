import os;WORK=os.environ.get('ATLAS_WORK','./')
import os,re
D=WORK+'anat/bp3d/assets/BodyParts3D_data/'
ids={f[:-4] for f in os.listdir(D+'stl')}
P=[]
for l in open(D+'parts_list_e.txt',encoding='utf8',errors='replace'):
    r=l.rstrip('\n').split('\t')
    if len(r)>1 and r[0].replace(':','') in ids: P.append((r[0].replace(':',''),r[1].replace(', nsn','')))
def m(rx,ex=None): return [p for p in P if re.search(rx,p[1]) and not(ex and re.search(ex,p[1]))]
G={
'cortex':m(r'gyrus|occipital lobe|superior parietal|insula$'),
'cerebellum':m(r'^cerebellum$'),'brainstem':m(r'^pons$|medulla oblongata|peduncle of midbrain|^midbrain'),
'deepbrain':m(r'corpus callosum|thalamus$|hippocampus|caudate|putamen|globus|amygdala|optic nerve|optic chiasm|optic tract'),
'ear':m(r'^ear$'),'eye':m(r'^eyeball$'),
'larynx':m(r'thyroid cartilage|hyoid bone'),'trachea':m(r'^trachea$'),'bronchi':m(r'^bronchus$'),
'lungs':m(r'lobe of (right |left )?lung'),
'heart':m(r'^wall of heart$'),'valves':m(r'tricuspid valve|pulmonary valve|mitral valve|aortic valve|papillary muscle'),
'corart':m(r'coronary artery'),'corvein':m(r'coronary sinus|cardiac vein|veins of left ventricle'),
'aorta':m(r'aorta|iliac artery|common carotid|subclavian artery|brachiocephalic artery|celiac|gastric artery|hepatic artery|splenic artery|mesenteric artery|renal artery'),
'veins':m(r'vena cava|iliac vein|brachiocephalic vein|jugular vein|subclavian vein|mesenteric vein|splenic vein|renal vein|portal'),
'pulart':m(r'^pulmonary artery$'),'pulvein':m(r'^pulmonary vein$'),
'spleen':m(r'^spleen$'),'esoph':m(r'^esophagus$'),'stomach':m(r'^stomach$'),'smallint':m(r'duodenum|jejunum|ileum'),
'colon':m(r'^colon$|^rectum$|^appendix$'),'liver':m(r'^liver$'),'gallbladder':m(r'^gallbladder$'),'pancreas':m(r'^pancreas$'),
'kidneys':m(r'(right|left) kidney$'),'ureters':m(r'ureter$'),'bladder':m(r'^urinary bladder$'),
'adrenals':m(r'adrenal gland'),'pituitary':m(r'^pituitary gland$|pineal'),'thymus':m('thymus'),
'testes':m(r'testis|epididymis|deferent duct'),'prostate':m(r'^prostate$|seminal vesicle'),
'skeleton':m(r'vertebra|rib$|sacrum|hip bone|clavicle|scapula|sternum|manubrium|xiphoid|humerus|femur|atlas$|axis$|coccyx|costal cartilage|mandible|maxilla|frontal bone|parietal bone|temporal bone|occipital bone|sphenoid|ethmoid|zygomatic bone|nasal bone|vomer|lacrimal|palatine|tooth|incisor|molar|canine|radius$|ulna$|carpal|phalanx|scaphoid|lunate|triquetral|pisiform|trapezi|capitate|hamate|concha',r'muscle|membrane|flexor|extensor|adductor|abductor|gemellus'),
'muscles':m(r'deltoid|pectoralis|rectus abdominis|external oblique|latissimus|trapezius|serratus anterior|sternocleido|sternohyoid|omohyoid|masseter|temporalis|frontalis|orbicularis|zygomaticus|buccinator|levator (labii|anguli)|depressor|mentalis|risorius|nasalis|procerus|digastric|mylohyoid|biceps brachii|brachialis|triceps|teres|infraspinatus|supraspinatus|rhomboid|gluteus|rectus femoris|vastus|sartorius|adductor longus|adductor magnus|gracilis|tensor|semitend|semimemb|biceps femoris|pectineus|scalenus|splenius|occipitalis|temporoparietalis|aponeurosis|brachioradialis|carpi|pronator teres|palmaris longus|extensor digit|levator scap|iliotibial|linea alba|iliocostalis lumb|longissimus thor|coracobrach|digitorum superf',r'cervicis minor'),
'skin':m(r'^skin$'),'diaphragm':m(r'^diaphragm$')}
if __name__=='__main__':
    for k,v in G.items(): print(k,len(v),sum(os.path.getsize(D+'stl/'+a+'.stl') for a,_ in v)//50000,'k', '' if len(v)>12 else [b for _,b in v])
