patient=[]
def manage_patient(action):
    if action=='add':
       patient.append({'id':input("enter patient id:"),'name':input("enter patient name:"), 'age':input("enter patient age:"),'disease':input("enter patient disease:")})
       print("\n patient added successfully!\n")
    elif action=='display':
        print("\n--list of patient--")
        if not patient:
            print("no patient in the system\n")
        else:
            for p in patient:
                print(f"id:{p['id']},name:{p['name']},age:{p['age']},disease:{p['disease']}")
                print()
    elif action=='search':
        patient_id=input("enter patient id to search:")
        for p in patient:
            if p['id']==patient_id:
                print(f"\n id:{p['id']},name:{p['name']},age:{p['age']},disease:{p['disease']}\n")
                return
        print("\n patient not found:\n")
    elif action=='delete':
        patient_id=input("enter patient id to delete:")
        for p in patient:
            if p['id']==patient_id:
                patient.remove(p)
                print("\n patient delete successfully:\n")
                return
        print("\n patient not found!\n")
def main():
    action={'1':'add','2':'display','3':'search','4':'delete'}
    while True:
        print("\n==========hospital management system=========")
        print("1.add patient")
        print("2.display patient")
        print("3.search patient") 
        print("4.delete patient") 
        print("5.exit")
        choice=input("enter your choice(1-5):")
        if choice in action:
            manage_patient(action[choice])
        elif choice=='5':
            print("\n thank you for using the system.goodbye!\n")
        else:
            print("\n invalid choice,please try again\n")
main()                       
              

         

                    