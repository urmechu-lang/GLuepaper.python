STudentinformativeinformation={
"id1":{"Name":"Turkey","Class":"69", "subject_intregation":"science"},
"id2":{"Name":"Gluepaper","Class":"86363","subject_intregation":"biodiversity"},
"id3":{"Name":"Turkey","Class":"69", "subject_intregation":"science"},
"id4":{"Name":"CHICKENLOVERMONKEYEATERpopopo","Class":"733","subject_intregation":"primatology"},             }
ikero={}
dumb_dumbum=[]
for student_id,details in STudentinformativeinformation.items():
    UNigie=(details["Name"],details["Class"],details["subject_intregation"])
    if UNigie not in dumb_dumbum:
        dumb_dumbum.append(UNigie)
        ikero[student_id]=details
for k,y in ikero.items():
    print(k,":",y)