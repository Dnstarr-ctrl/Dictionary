student_data={'id_1':{"Name": "Sara", "Age": 12, "Gender":"Girl"},'id_2':{"Name": "Divena", "Age": 12, "Gender":"Girl"},"id_3" :{"Name": "Rohan", "Age": 11, "Gender":"Boy"},"id_4" :{"Name": "Soham", "Age": 11, "Gender":"Boy"},"id_5" :{"Name": "Soham", "Age": 11, "Gender":"Boy"}}
result={}
listwow=[]
for d,a in student_data.items():
    tuplewoww=(a["Name"],a["Age"],a["Gender"])
    if tuplewoww not in listwow:
        listwow.append(tuplewoww)
        result[d]=a
    print(result)