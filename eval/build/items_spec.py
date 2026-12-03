# gene, PMID, year, journal, aliases, phenotype HPO labels (None => no phenotype item)
CLASSIC = [
 ("CFTR","2475911",1989,"Science",[],["Recurrent respiratory infections","Bronchiectasis","Exocrine pancreatic insufficiency","Meconium ileus","Elevated sweat chloride","Failure to thrive"]),
 ("HTT","8458085",1993,"Cell",["IT15","HD"],["Chorea","Dementia","Depression","Irritability","Dysarthria","Adult onset"]),
 ("FBN1","1852208",1991,"Nature",["FIBRILLIN","FIBRILLIN-1","FIBRILLIN 1"],["Ectopia lentis","Aortic root aneurysm","Arachnodactyly","Pectus excavatum","Tall stature","Increased arm span"]),
 ("MECP2","10508514",1999,"Nat Genet",[],["Developmental regression","Loss of ability to perform purposeful hand movements","Stereotypical hand wringing","Acquired microcephaly","Episodic hyperventilation","Seizure"]),
 ("FGFR3","7913883",1994,"Cell",[],["Rhizomelia","Macrocephaly","Frontal bossing","Midface retrusion","Trident hand","Lumbar hyperlordosis","Short stature"]),
 ("ATP7B","8298639",1993,"Nat Genet",[],["Hepatic failure","Kayser-Fleischer ring","Tremor","Dysarthria","Hemolytic anemia","Decreased serum ceruloplasmin"]),
 ("SMN1","7813012",1995,"Cell",["SMN","SMNT"],["Generalized hypotonia","Proximal muscle weakness","Areflexia","Tongue fasciculations","Infantile onset","Respiratory insufficiency"]),
 ("KCNQ1","8528244",1996,"Nat Genet",["KVLQT1"],["Prolonged QT interval","Syncope","Torsade de pointes","Sudden cardiac death"]),
 ("SCN1A","11359211",2001,"Am J Hum Genet",["NAV1.1"],["Febrile seizures","Hemiclonic seizures","Myoclonic seizures","Status epilepticus","Ataxia","Global developmental delay","Infantile onset"]),
 ("PTPN11","11704759",2001,"Nat Genet",["SHP2","SHP-2"],["Hypertelorism","Downslanted palpebral fissures","Low-set, posteriorly rotated ears","Webbed neck","Pulmonic stenosis","Short stature","Pectus excavatum"]),
 ("TCOF1","8563749",1996,"Nat Genet",["TREACLE"],["Downslanted palpebral fissures","Malar flattening","Micrognathia","Lower eyelid coloboma","Microtia","Conductive hearing impairment"]),
 ("GJB2","9139825",1997,"Nature",["CX26","CONNEXIN 26","CONNEXIN-26"],["Congenital sensorineural hearing impairment","Autosomal recessive inheritance"]),
 ("ABCA4","9054934",1997,"Nat Genet",["ABCR"],["Macular dystrophy","Yellow/white lesions of the retina","Reduced visual acuity","Central scotoma","Childhood onset"]),
 ("FMR1","1710175",1991,"Cell",["FMR-1"],["Intellectual disability","Macroorchidism","Long face","Prominent ears","Autistic behavior","Hyperactivity"]),
 ("TSC2","8269512",1993,"Cell",["TUBERIN"],["Hypomelanotic macule","Facial angiofibroma","Cortical tubers","Subependymal nodules","Seizure","Renal angiomyolipoma","Cardiac rhabdomyoma"]),
 ("DMD","3607877",1987,"Cell",["DYSTROPHIN"],["Calf muscle hypertrophy","Proximal muscle weakness","Gowers sign","Elevated circulating creatine kinase concentration","Waddling gait","Dilated cardiomyopathy","Childhood onset"]),
 ("NF1","2134734",1990,"Science",["NEUROFIBROMIN"],["Cafe-au-lait spot","Axillary freckling","Neurofibromas","Lisch nodules","Optic nerve glioma"]),
 ("PKD1","8004675",1994,"Cell",["POLYCYSTIN-1","PC1"],["Multiple renal cysts","Enlarged kidney","Hypertension","Hepatic cysts","Intracranial berry aneurysm","Chronic kidney disease","Adult onset"]),
 ("PAX6","1684738",1991,"Cell",[],["Aniridia","Nystagmus","Foveal hypoplasia","Cataract","Glaucoma","Corneal pannus","Ptosis"]),
 ("WT1","2154702",1990,"Nature",[],["Wilms tumor","Nephrotic syndrome","Ambiguous genitalia, 46,XY","Focal segmental glomerulosclerosis","Hypertension","End-stage renal disease"]),
 ("CDKL5","15499549",2004,"Am J Hum Genet",["STK9"],["Infantile spasms","Neonatal onset of seizures","Severe global developmental delay","Cortical visual impairment","Hypotonia","Absent speech","Stereotypical hand wringing"]),
 ("TP53","1978757",1990,"Science",["P53"],["Osteosarcoma","Breast carcinoma","Soft tissue sarcoma","Adrenocortical carcinoma","Glioblastoma","Childhood onset","Leukemia"]),
 ("SHH","8896572",1996,"Nat Genet",[],["Alobar holoprosencephaly","Solitary median maxillary central incisor","Hypotelorism","Cleft palate","Microcephaly","Midface hypoplasia","Seizure"]),
 ("JAG1","9207788",1997,"Nat Genet",[],["Neonatal cholestasis","Paucity of interlobular bile ducts","Peripheral pulmonary artery stenosis","Butterfly vertebrae","Posterior embryotoxon","Triangular face","Pruritus"]),
 ("CHD7","15300250",2004,"Nat Genet",[],["Coloboma","Choanal atresia","Semicircular canal agenesis","Facial palsy","Hypogonadotropic hypogonadism","Ventricular septal defect","Malformed external ears"]),
 ("SOX9","7990924",1994,"Nature",[],["Bowing of the long bones","Pierre-Robin sequence","Hypoplastic scapulae","Disorder of sex development","Respiratory insufficiency","Narrow chest","Talipes equinovarus"]),
 ("SLC26A4","9398842",1997,"Nat Genet",["PDS"],["Sensorineural hearing impairment","Enlarged vestibular aqueduct","Goiter","Mondini malformation","Abnormal perchlorate discharge test"]),
 ("HFE","8696333",1996,"Nat Genet",[],["Hepatic fibrosis","Diabetes mellitus","Hyperpigmentation of the skin","Elevated serum ferritin","Increased transferrin saturation","Arthropathy","Adult onset"]),
 ("EYA1","9020840",1997,"Nat Genet",[],["Preauricular pit","Branchial cyst","Mixed hearing impairment","Renal hypoplasia","Cup-shaped ear","Lacrimal duct stenosis"]),
]
RECENT = {"HSPD1":"39500555","WDR83OS":"39471804","COQ8B":"39226897","SENP7":"38972567","EZH1":"38814056","ANO4":"38744284","ZFTRAF1":"38641995","GTF3C5":"38520561","SNF8":"38423010","SNUPN":"38366623","ZFX":"38325380","SP9":"38288683","CEP295":"38154379","CAD":"37984840","KIF5B":"37934770","NSUN6":"37226891","HMGCR":"37167966","CNOT9":"37092538","CRIPT":"37013901","NAE1":"36608681"}
POST = {"BRSK1":"42805187","ZNF536":"42697193","LRP1":"42649465","CACNB4":"42570371","CDK20":"42409022","NPTN":"42387534","DNAH12":"42321500","TMEM63B":"42259295","BPNT1":"42166360","DSCAM":"42063257","BORCS5":"42012897","FAT3":"41937739","IL2RA":"41758964","FLNB":"42209213","IRAK4":"42103176","CHCHD4":"41981912"}
RECENT_IDS=list(RECENT.values()); POST_IDS=list(POST.values())

ALIASES={"HSPD1":["HSP60"],"COQ8B":["ADCK4"],"CNOT9":["RQCD1"],"ANO4":["TMEM16D"],"SNF8":["VPS22"],"NAE1":["APPBP1"],"SNUPN":["SNURPORTIN-1"],"WDR83OS":["ASTEROID","C19ORF56"],"CEP295":["KIAA1731"],"ZFTRAF1":["C14ORF166"],"NPTN":["NEUROPLASTIN"],"LRP1":["LRP-1"],"IL2RA":["CD25"]}
