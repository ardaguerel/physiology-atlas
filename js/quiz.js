/* Question bank. e: answerable from the first two depths, h: needs the last two.
   Each entry: topic index, question, right answer, two wrong ones, explanation. The page places the right answer. */
const QUIZ={
nerve:{e:[
[0,'What happens if a stimulus does not reach threshold?','No action potential fires','A smaller action potential fires','A slower action potential fires','The action potential is all or nothing. Below threshold the membrane shows only a small local change that fades.'],
[1,'How does a message usually cross from one nerve cell to the next?','A chemical crosses a tiny gap','The pulse jumps the gap as a spark','The two cells fuse for a moment','The gap is the synapse, and the chemical is a neurotransmitter.'],
[2,'What does myelin do for a nerve fibre?','It lets the signal travel much faster','It feeds the fibre with glucose','It makes the signal larger','The signal jumps between gaps in the wrapping.'],
[3,'In most people, which side of the brain leads for speech and language?','The left side','The right side','Both sides equally','This is why aphasia usually follows damage on the left.'],
[4,'Which part of the nervous system prepares the body for action?','The sympathetic division','The parasympathetic division','The motor cortex','It speeds the heart and widens the airways. The parasympathetic division supports rest and digestion.']],h:[
[0,'What mainly causes the absolute refractory period?','Inactivated sodium channels','Potassium channels stuck shut','Empty synaptic vesicles','After opening, sodium channels inactivate and cannot reopen until the membrane repolarises.'],
[1,'What must happen before an NMDA receptor passes current?','Glutamate binds and the membrane is depolarised','GABA binds and the membrane is hyperpolarised','Acetylcholine binds, at any voltage','Depolarisation drives out the magnesium ion that blocks the channel.'],
[4,'Which transmitter do sympathetic nerves release onto most sweat glands?','Acetylcholine','Noradrenaline','Dopamine','Sweat glands are the exception. Most other sympathetic endings release noradrenaline.']]},
vision:{e:[
[0,'Which part of the eye does most of the bending of light?','The cornea','The lens','The iris','The lens makes the fine adjustment for near and far.'],
[2,'Where is vision sharpest?','At the fovea','At the optic disc','At the edge of the retina','Cones crowd together there.'],
[4,'Why does each eye have a blind spot?','Nerve fibres leave there, so there are no light sensors','The lens casts a permanent shadow on that part of the retina','Blood vessels cover the pupil','The spot is the optic disc. The other eye and the brain fill the gap.'],
[2,'Which cells let you see in very dim light?','Rods','Cones','Ganglion cells of the fovea','Rods are sensitive but give no colour and little detail.'],
[0,'Why do many people need reading glasses after about 45?','The lens has stiffened','The retina has grown thinner','The pupil can no longer open','The ciliary muscle still works, but the lens no longer rounds up enough.']],h:[
[1,'Light strikes a rod that has adapted to the dark. What happens?','Cyclic GMP falls and the cell hyperpolarises','Cyclic GMP rises and the cell depolarises','Cyclic GMP is unchanged and more glutamate leaves','Phosphodiesterase breaks down cyclic GMP, the channels close, and less glutamate is released.'],
[3,'Where does most aqueous humour leave the eye?','Through the trabecular meshwork','Through the uveoscleral route','Through the optic disc','About a fifth takes the uveoscleral route, which is the one prostaglandin drops enhance.'],
[4,'A tumour presses on the middle of the optic chiasm. Which vision is lost?','The outer half of the view in both eyes','The same half of the view in both eyes','All vision in one eye','Fibres from the nasal half of each retina cross there, and they carry the outer field.']]},
hear:{e:[
[1,'Where in the cochlea are high-pitched sounds detected?','At the base, near the oval window','At the apex, the far end','Evenly along its length','The base is narrow and stiff, so it responds best to high frequencies.'],
[0,'What do the three tiny bones of the middle ear do?','Pass vibration from the eardrum to the inner ear','Turn vibration into electrical signals for the nerve','Keep the head in balance','They also concentrate the force, so sound is not lost on entering fluid.'],
[2,'What happens to human hair cells that have been destroyed?','They do not grow back','They regrow within weeks','Nerve fibres take over their work','This is why noise damage lasts and prevention matters.'],
[3,'What do the semicircular canals detect?','Turning of the head','Pitch of a sound','Pressure behind the eardrum','The utricle and saccule detect tilt and movement in a straight line.'],
[0,'What does the Eustachian tube do?','Keeps pressure equal across the eardrum','Carries sound waves directly to the cochlea','Drains fluid from the cochlea','It opens when you swallow, which is why swallowing helps on a plane.']],h:[
[2,'Which ion carries most of the transduction current into hair cells?','Potassium','Sodium','Chloride','Endolymph is unusually rich in potassium, so potassium flows in and depolarises the cell.'],
[1,'What do outer hair cells add to hearing?','They amplify and sharpen the wave','They send most signals to the brain','They produce endolymph','They change length through the protein prestin. Inner hair cells send most of the signal.'],
[3,'Turning the head in bed brings on brief spinning. What is the usual mechanism?','Crystals have moved into a semicircular canal','The endolymph has lost its potassium','The stapes has become fixed','This is benign positional vertigo. The crystals make the canal respond to gravity.']]},
voice:{e:[
[2,'What usually happens to breathing during the throat phase of a swallow?','It stops briefly','It speeds up','It continues through the nose','The airway closes for about a second, which protects the lungs.'],
[0,'What makes the basic buzz of the voice?','Vocal folds vibrating in moving air','The tongue striking the palate','The epiglottis fluttering','Air from the lungs drives the folds. The space above then shapes the sound.'],
[1,'What mainly makes one vowel differ from another?','The shape of the space above the vocal folds','The speed of the vocal folds','The amount of air left in the lungs before speaking','Moving the tongue changes which frequencies are strengthened.'],
[3,'What does silent aspiration mean?','Material enters the airway without a cough','Material enters the nose without a sneeze','Food sticks in the oesophagus without pain','It can follow a stroke, and a quiet meal does not rule it out.'],
[4,'Besides wetting food, what does saliva do?','It protects the teeth','It digests most protein','It kills every microbe in food','It buffers acid and brings calcium and phosphate to the enamel. It also begins to digest starch.']],h:[
[0,'Which muscle opens the vocal folds?','Posterior cricoarytenoid','Lateral cricoarytenoid','Cricothyroid','It is the only abductor, so losing it on both sides threatens the airway.'],
[2,'Besides relaxation of the sphincter and pressure from the bolus, what opens the upper oesophageal sphincter?','Upward and forward pull of the hyoid and larynx','Contraction of the diaphragm just before the swallow','Closure of the soft palate','Weak hyolaryngeal movement leaves residue above the sphincter.'],
[3,'Which nerve carries sensation from above the vocal folds?','Internal branch of the superior laryngeal nerve','Recurrent laryngeal nerve, a branch of the vagus','Hypoglossal nerve','The recurrent laryngeal nerve serves the area below the folds.']]},
lung:{e:[
[4,'What is the main everyday trigger for the urge to breathe?','Rising carbon dioxide','Falling oxygen in the blood','An empty lung','Carbon dioxide forms acid in brain fluid, and central chemoreceptors respond to it.'],
[0,'What happens to the diaphragm when you breathe in?','It contracts and flattens','It relaxes and rises','It stays still while the lungs pull','The chest gets bigger, pressure falls and air flows in.'],
[2,'Where does oxygen pass into the blood?','In the alveoli','In the windpipe','In the larger bronchi','The walls there are extremely thin and wrapped in capillaries.'],
[3,'How does most oxygen travel in blood?','Bound to haemoglobin','Dissolved in plasma','Inside white cells','About 98% is bound. Only a little is dissolved.'],
[1,'What is residual volume?','Air that stays after you breathe out fully','Air moved in and out during one quiet breath','The most you can blow out','It keeps the alveoli open. Simple spirometry cannot measure it.']],h:[
[3,'Exercise warms and acidifies muscle. What happens to the oxygen curve there?','It shifts right and releases oxygen','It shifts left and holds oxygen','It keeps its place','A right shift lowers affinity, so haemoglobin unloads more oxygen where it is needed.'],
[2,'Which cause of low blood oxygen improves least with extra oxygen?','Shunt','Ventilation/perfusion mismatch','Hypoventilation','Shunted blood never meets the gas, so a richer mixture cannot reach it.'],
[1,'What does a low FEV₁/FVC ratio point to?','Airflow obstruction','Lung restriction','A weak heart','In restriction both values fall together, so the ratio stays normal or rises.']]},
heart:{e:[
[1,'What makes the second heart sound (“dub”)?','The aortic and pulmonary valves closing','The atria contracting to fill the ventricles','Blood entering the ventricles','They snap shut when ventricular pressure falls below arterial pressure.'],
[0,'Where does the right side of the heart send blood?','To the lungs','To the brain','To the whole body','The left side serves the rest of the body.'],
[2,'What normally sets the pace of the heartbeat?','The sinoatrial node','The atrioventricular node','The vagus nerve','The vagus only adjusts it. The node beats without any nerve.'],
[3,'The heart beats 70 times a minute and ejects 70 mL each time. What is its output?','About 5 L a minute','About 1 L a minute','About 10 L a minute','Cardiac output is heart rate times stroke volume.'],
[4,'You stand up and blood pressure dips. What responds first?','Pressure sensors in the large arteries','Hormones released slowly by the kidneys','Thirst','Baroreceptors speed the heart and narrow vessels within seconds.']],h:[
[3,'Preload rises and nothing else changes. What happens to stroke volume in a healthy heart?','It rises','It falls','It stays the same','This is the Frank–Starling mechanism.'],
[0,'When does the left ventricle receive most of its coronary flow?','In diastole','In systole','Evenly through the beat','In systole the muscle squeezes its own vessels. A fast rate shortens diastole and cuts supply.'],
[2,'Which current carries the upstroke in a pacemaker cell?','L-type calcium','Fast sodium','Inward rectifier potassium','Ventricular cells use fast sodium, so their upstroke is much steeper.']]},
blood:{e:[
[2,'What sets the soft platelet plug into a firm clot?','Fibrin','Albumin','Erythropoietin','Thrombin turns fibrinogen into fibrin, which forms the mesh.'],
[0,'What makes up a little over half of blood?','Plasma','Red cells','White cells','Plasma is mostly water, with proteins, salts and nutrients.'],
[1,'Where are red blood cells made in adults?','In the bone marrow','In the spleen','In the kidneys','The kidneys send the signal, erythropoietin. The spleen clears old cells.'],
[3,'Which red cells can a person with group O receive?','Only group O','Groups A and O','Any group','Group O plasma holds both anti-A and anti-B. RhD must be matched as well.'],
[0,'Which blood cells help to stop bleeding?','Platelets','Neutrophils','Lymphocytes','They stick to the damaged wall and to one another.']],h:[
[2,'Which test mainly reflects the extrinsic pathway?','PT','APTT','Bleeding time','PT is started with tissue factor and is sensitive to factor VII.'],
[1,'Inflammation raises hepcidin. What follows?','Iron is trapped in macrophages','Iron floods out of the gut into blood','The kidneys stop making erythropoietin','Hepcidin breaks down ferroportin, the only way iron leaves cells.'],
[3,'Why can anti-D harm a fetus when anti-A usually does not?','Anti-D is IgG and crosses the placenta','Anti-D is IgM and crosses the placenta','Anti-D is made by the fetus','Natural anti-A and anti-B are mainly IgM, which stays on the mother’s side.']]},
immune:{e:[
[0,'Which cells usually reach a bacterial infection first in large numbers?','Neutrophils','B cells','Plasma cells','They swallow and kill bacteria, and they live only hours to days.'],
[3,'What is an antibody?','A protein that locks on to one target','A cell that swallows germs','A chemical that raises temperature','Antibodies block germs and toxins and mark them for removal.'],
[4,'How does a vaccine protect you?','It creates memory without the illness','It kills germs already in the body','It adds ready-made antibodies for life','Memory cells react faster and more strongly at the next meeting.'],
[2,'Where do scout cells show pieces of germs to T cells?','In the lymph nodes','In the thymus','In the red marrow','This is why nodes swell during an infection.'],
[4,'Where do T cells learn to spare your own body?','In the thymus','In the spleen','In the tonsils','T cells that react too strongly to the body are removed there.']],h:[
[3,'Which antibody crosses the placenta?','IgG','IgM','Secretory IgA','Receptors on the placenta carry IgG across.'],
[2,'What second signal does a naive T cell need?','B7 on the dendritic cell binding CD28','C3b on the dendritic cell binding an IgE receptor','PD-L1 binding PD-1','Without it the T cell becomes unresponsive.'],
[1,'A person has repeated Neisseria infections. Which defect fits best?','Lack of complement parts C5 to C9','Lack of IgE on mast cells and basophils','Lack of platelets','These parts build the membrane attack complex, which matters most against Neisseria.']]},
gut:{e:[
[3,'Where does most absorption take place?','Small intestine','Stomach','Large intestine','Its folds, villi and microvilli give it by far the largest surface.'],
[1,'What does stomach acid do?','Kills germs and starts protein breakdown','Breaks fat into droplets for the small intestine','Absorbs sugar into the blood','Mucus and bicarbonate protect the lining from it.'],
[2,'What does bile do?','Breaks fat into small droplets','Cuts protein into amino acids','Neutralises starch','The liver makes it and the gallbladder stores it. Bile contains no digestive enzymes.'],
[0,'What moves food along the gut?','Waves of muscle contraction','Gravity, as long as you are upright','The flow of bile','The waves are called peristalsis, and they work even when you lie down.'],
[0,'What is the main job of the large intestine?','Recovering water and housing bacteria','Making most digestive enzymes','Absorbing most sugars','By the time contents arrive, most nutrients have been taken up.']],h:[
[2,'Which hormone mainly brings bicarbonate from the pancreas?','Secretin','Gastrin','Motilin','Acid entering the duodenum releases secretin.'],
[3,'The terminal ileum has been removed. Which vitamin is most at risk?','Vitamin B12','Vitamin C','Folate','B12 bound to intrinsic factor is taken up there. Bile salts are recovered there too.'],
[3,'Why does oral rehydration solution contain glucose?','Glucose brings sodium in with it, and water follows','Glucose slows the gut so that water has time to enter','Glucose blocks chloride loss directly','SGLT1 carries sodium and glucose together. It keeps working in most infectious diarrhoea.']]},
kidney:{e:[
[1,'Which part of the nephron returns the most sodium and water?','Proximal tubule','Loop of Henle','Collecting duct','It returns about two thirds of both.'],
[0,'What normally stays in the blood when the kidney filters it?','Cells and most proteins','Salt and glucose','Water and urea','Protein in the urine suggests a damaged filter.'],
[2,'You are short of water. What do the kidneys do?','Make a small amount of dark urine','Make a large amount of pale urine','Stop filtering blood','The hormone ADH tells them to save water.'],
[3,'What do the kidneys release when blood pressure falls?','Renin','Insulin','Bile','Renin leads to angiotensin II, which narrows vessels, and aldosterone, which saves sodium.'],
[4,'Which two organs keep blood pH steady?','Lungs and kidneys','Liver and spleen','Heart and stomach','The lungs act in minutes and the kidneys over days.']],h:[
[2,'How does ADH make urine more concentrated?','It adds water channels to the collecting duct','It raises the filtration rate','It blocks sodium transport in the loop','Aquaporin-2 lets water follow the osmotic gradient out of the duct.'],
[1,'Which transporter do loop diuretics block?','NKCC2 in the thick ascending limb','NCC in the distal tubule','ENaC in the collecting duct','Thiazides block NCC, and amiloride blocks ENaC.'],
[3,'What does too much aldosterone do to the blood?','Lowers potassium and raises pH','Raises potassium and lowers pH','Lowers sodium and lowers pH','Sodium entry makes the lumen negative and drives potassium and hydrogen ions out.']]},
horm:{e:[
[1,'What does insulin do after a meal?','Lowers blood glucose','Raises blood glucose','Slows the heart','It moves glucose into muscle and fat and promotes storage in the liver.'],
[0,'Why does a hormone act on some cells and not on others?','Only some cells have its receptor','It is carried only to certain organs','Other cells break it down at once','Blood carries hormones everywhere, so the receptor decides.'],
[2,'What does too much thyroid hormone do?','Speeds the body up','Slows the body down','Lowers blood calcium','A fast pulse, weight loss and feeling hot are typical.'],
[1,'You have not eaten for hours. Which hormone tells the liver to release glucose?','Glucagon','Insulin','Thyroxine','It comes from the alpha cells of the pancreas.'],
[3,'Which hormone do the adrenal glands release in lasting stress?','Cortisol','Insulin','Oxytocin','The hypothalamus and pituitary give the order.']],h:[
[2,'TSH is high and free T4 is low. Where is the fault most likely?','The thyroid gland','The pituitary','The hypothalamus','The pituitary is responding properly to a thyroid that is not producing enough.'],
[3,'Why must long-term steroid tablets not be stopped suddenly?','The person’s own adrenals have been suppressed','The tablets store potassium in bone','Insulin release would stop','CRH and ACTH fall during treatment and the cortex shrinks, so an adrenal crisis can follow.'],
[1,'Glucose by mouth releases more insulin than the same amount by vein. Why?','Gut hormones boost insulin release','Glucose by vein never reaches the pancreas','The liver makes insulin after meals','GLP-1 and GIP cause this incretin effect.']]},
muscle:{e:[
[0,'When a muscle shortens, what happens to the filaments?','They slide and overlap more','They shrink','They dissolve and re-form','Filament length stays the same; the overlap changes.'],
[1,'Which chemical do nerves use to tell skeletal muscle to contract?','Acetylcholine','Adrenaline','Insulin','It starts an electrical signal in the fibre, which releases calcium.'],
[3,'Which fibres suit a marathon runner?','Slow fibres that use oxygen','Fast fibres that tire quickly','Smooth muscle fibres','Slow (type I) fibres resist fatigue.'],
[2,'How does the body increase the force of a muscle?','It uses more motor units and fires them faster','It makes each filament longer','It adds new muscle fibres within a few seconds of effort','A motor unit is one nerve cell and all its fibres.'],
[0,'What supplies energy directly to the filaments?','ATP','Oxygen','Calcium','Oxygen helps to make ATP. Calcium is the switch.']],h:[
[1,'What does calcium bind to in skeletal muscle to allow contraction?','Troponin','Myosin light chain kinase','Titin','Troponin then moves tropomyosin off the binding sites. Smooth muscle uses calmodulin instead.'],
[0,'Why do muscles stiffen after death?','Without ATP, myosin cannot let go of actin','Calcium has completely left the muscle fibres','Titin has broken','ATP binding is the step that detaches the head.'],
[2,'Which motor units are recruited first in a gentle movement?','The smallest','The largest','Those with the fastest fibres','This is the size principle. It gives fine control at low force.']]},
bone:{e:[
[1,'What happens to healthy adult bone over time?','Small areas are removed and rebuilt all the time','It stays the same after growth ends','It only gains mineral','Osteoclasts remove old bone and osteoblasts replace it.'],
[0,'Where is almost all the body’s calcium?','In the skeleton','In the blood','In the muscles','About 99% is there. The little in blood is tightly controlled.'],
[4,'What does vitamin D do for calcium?','Helps the gut absorb it','Pushes it out through the kidney','Turns it into bone by itself','Without enough vitamin D, most calcium in food passes straight through.'],
[2,'What does weeks of bed rest do to bone?','It weakens it','It strengthens it','It has no effect','Bone keeps what it uses. Its cells sense load.'],
[3,'Which glands respond when blood calcium falls?','The parathyroid glands','The adrenal glands','The salivary glands','They release PTH, which brings calcium back up.']],h:[
[3,'How does the pattern of PTH change its effect on bone?','Constant PTH breaks bone down; pulses build it','Constant PTH builds bone; pulses break it down','The pattern makes no difference','Constant exposure raises RANKL. Short pulses favour osteoblasts.'],
[4,'Which blood test best shows vitamin D stores?','25-hydroxyvitamin D','1,25-dihydroxyvitamin D (calcitriol)','Calcitonin','Calcitriol is held steady by PTH, so it can look normal when stores are low.'],
[0,'A person hyperventilates and their fingers tingle. What has happened to calcium?','More binds to albumin, so the free part falls','Total calcium has doubled','Calcium has moved into bone within seconds','Alkalosis frees binding sites on albumin. Nerves then fire too easily.']]},
skin:{e:[
[4,'At rest indoors, how does the body lose most heat?','Infrared radiation from the skin','Evaporation of sweat','Contact with solid objects','Radiation carries about 60%, evaporation about 22%.'],
[0,'What is the outermost layer of skin made of?','Dead, tough cells','Living cells that divide','Fat and small vessels','Cells divide in the deepest layer and die on the way up.'],
[2,'Which sensors are best at feeling vibration?','Pacinian corpuscles','Merkel cells','Hair follicles','They lie deep in the skin. Merkel cells feel edges and steady pressure.'],
[4,'Why does sweating cool you?','Water takes heat with it as it evaporates','Sweat is colder than the blood','Sweat blocks heat from outside','Sweat that drips off does not cool you, which is why humid heat is dangerous.'],
[1,'What gives skin its strength?','Collagen in the dermis','Fat beneath the dermis','Pigment in the epidermis','Elastin adds spring. The fat layer cushions and insulates.']],h:[
[3,'Why can inflamed skin burn at normal body temperature?','Acid lowers the opening temperature of TRPV1','Acid raises the opening temperature of TRPV1','Cold receptors stop working','The threshold falls from about 42 °C to between 35 and 37 °C.'],
[1,'Friction splits the skin in dystrophic epidermolysis bullosa. What is missing?','Type VII collagen','Keratin in the basal cells','Melanin','It forms the fibrils that anchor epidermis to dermis.'],
[2,'Where does the pathway for fine touch cross to the other side?','In the medulla','In the spinal cord, near its entry level','In the skin','The pain and temperature pathway crosses in the cord, so one lesion can split the two senses.']]},
repro:{e:[
[0,'Which hormone dominates the second half of the cycle?','Progesterone','Oestrogen','FSH','The corpus luteum makes progesterone, which stabilises the lining.'],
[0,'What is a period?','The womb lining being shed','The egg leaving the ovary','The follicle filling with fluid','It happens when no pregnancy has started and progesterone falls.'],
[2,'Where does the egg usually meet the sperm?','In the uterine tube','In the ovary','In the vagina','The embryo then travels to the womb and implants about 6 to 10 days after ovulation.'],
[2,'Which hormone do pregnancy tests detect?','hCG','FSH','Testosterone','The early placenta makes it.'],
[1,'What temperature suits sperm production best?','A little below body temperature','Exactly body temperature','A little above body temperature','This is why the testes sit outside the abdomen.']],h:[
[0,'What triggers the LH surge?','Sustained high oestradiol','Falling progesterone','Rising inhibin','High oestradiol for about two days switches its feedback from negative to positive.'],
[1,'A man takes testosterone injections. What happens to his sperm production?','It falls, because LH is suppressed','It rises with the blood level','It is unchanged','Less LH means less testosterone inside the testis, and that local level drives spermatogenesis.'],
[3,'Why does a continuous GnRH agonist lower sex hormones?','The pituitary stops responding without pulses','It destroys the ovaries or testes','It blocks oestrogen receptors','Pulses keep the pituitary responsive. A steady signal desensitises it after a brief flare.']]}
};
