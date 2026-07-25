class sanjivni():
    
    def __init__(self):
        self.patients = []

    def load_patients(self):
        try:
            with open ("SANJIVINI.txt","r") as file:
                lines = file.readlines()

                for i in range(0,len(lines),9):
                    try:
                        patient_id = lines[i].strip().split("=",1)[1].strip()
                        patient_name = lines[i+1].strip().split("=",1)[1].strip()
                        patient_age = lines[i+2].strip().split("=",1)[1].strip()
                        patient_contact = lines[i+3].strip().split("=",1)[1].strip()
                        patient_admit_date = lines[i+4].strip().split("=",1)[1].strip()
                        patient_discharge_date = lines[i+5].strip().split("=",1)[1].strip()
                        patient_admit_cause = lines[i+6].strip().split("=",1)[1].strip()
                        patient_room_no = lines[i+7].strip().split("=",1)[1].strip()
                        self.patients.append([patient_id,patient_name,patient_age,patient_contact,patient_admit_date,patient_discharge_date,patient_admit_cause,patient_room_no])

                    except (IndexError,ValueError):
                        print("Error in loading patient rrcord.")

        except FileNotFoundError:
            print("No previous patient record found.") 

    def save_patients(self):
        with open ("SANJIVINI.txt","w") as file:
            for i in self.patients :
                file.write(f"Patient I'd = {i[0]}\n")
                file.write(f"Patient Name = {i[1]}\n")
                file.write(f"Patient Age = {i[2]}\n")
                file.write(f"Patient Contact = {i[3]}\n")
                file.write(f"Patient Admit date = {i[4]}\n")
                file.write(f"Patient Discharge date = {i[5]}\n")
                file.write(f"Patient Admit cause = {i[6]}\n")
                file.write(f"Patient Room number = {i[7]}\n\n")

    def add_patients(self):
        patient_id = input("Enter Patient's i'd : ")
        patient_name = input("Enter Patient's Name : ")
        patient_age = input("Enter Patient's Age : ")

        while True:

            try:
                patient_contact = input("Enter Patient's Contact : ")

                if len(str(patient_contact))==10 and patient_contact.isdigit():
                    break

                else:
                    print("Mobile number must contain 10 digits only.")

            except ValueError:
                print("Enter a valid number.")

        patient_admit_date = input("Enter Patient's date of Admit  : ")
        patient_discharge_date = input("Enter Patient's date of Discharge : ")
        patient_admit_cause = input("Enter Patient's cause  of Admitting : ")
        patient_room_no = input("Enter Patient's Room number : ")
        self.patients.append([patient_id,patient_name,patient_age,patient_contact,patient_admit_date,patient_discharge_date,patient_admit_cause,patient_room_no])
        self.save_patients()

    def view_patients(self):
        if len(self.patients) == 0:
            print("No record found.")

        else:
            for number, j in enumerate(self.patients,start=1):
                print(f"{number}. Patient's I'd = {j[0]}")
                print(f"Patient's Name = {j[1]}")
                print(f"Patient's Age = {j[2]}")
                print(f"Patient's Contact = {j[3]}")
                print(f"Patient's Date of admit = {j[4]}")
                print(f"Patient's Date of discharge = {j[5]}")
                print(f"Patient's Cause of admit = {j[6]}")
                print(f"Patient's Room mumber = {j[7]}\n\n")

    def search_patients(self):
        p_id = input("Enter Patient I'd : ")

        if len(self.patients)==0:
            print("No record is registered .")

        else:
            found = False
            for k in  self.patients:
                if p_id == k[0]:
                    print(f"Patient's I'd = {k[0]}")
                    print(f"Patient's Name = {k[1]}")
                    print(f"Patient's Age = {k[2]}")
                    print(f"Patient's Contact = {k[3]}")
                    print(f"Patient's Date of admit = {k[4]}")
                    print(f"Patient's Date of discharge = {k[5]}")
                    print(f"Patient's Cause of admit = {k[6]}")
                    print(f"Patient's Room mumber = {k[7]}")
                    found = True
                    break

            if found == False:
                print("No such patient I'd found in record.")

    def update_patients(self):
        if len(self.patients) == 0:
            print("No record found.")
            return

        p_id = input("Please enter the Patient I'd : ")
        found = False
        for index , k in enumerate (self.patients):
                    if p_id == k[0]:
                        print(f"{index+1}.Patient's I'd = {k[0]}")
                        print(f"{index+1}.Patient's Name = {k[1]}")
                        print(f"{index+1}.Patient's Age = {k[2]}")
                        print(f"{index+1}.Patient's Contact = {k[3]}")
                        print(f"{index+1}.Patient's Date of admit = {k[4]}")
                        print(f"{index+1}.Patient's Date of discharge = {k[5]}")
                        print(f"{index+1}.Patient's Cause of admit = {k[6]}")
                        print(f"{index+1}.Patient's Room mumber = {k[7]}")
                        found = True
                        break
        if found == False:
            print("No such patient found.")    
            return

        
        new_id = input("Enter Patient's new I'd : ")
        new_name = input("Enter Patient's new Name : ")
        new_age = input("Enter Patient's new Age : ")
        while True:
            try:
                new_contact = input("Enter Patient's new Contact : ")
                if len(str(new_contact))==10 and new_contact.isdigit():
                    break
                else:
                    print("Mobile number must contain 10 digits only.")
            except ValueError:
                print("Enter a valid moboile nummber.")        
        new_date_of_admit = input("Enter Patient's new Date of Admit : ")
        new_date_of_discharge = input("Enter Patient's new date of discharge : ")
        new_cause_of_admit = input("Enter Patient's new cause of admit: ")
        new_patients_room_number = input("Enter Patient's new Room number: ")

        self.patients[index] = [new_id,new_name,new_age,new_contact,new_date_of_admit,new_date_of_discharge,new_cause_of_admit,new_patients_room_number]
        self.save_patients()
             
    def delete_patients(self):
        if len(self.patients) == 0:
            print("No record found.")
            return
        
        p_id = input("Please enter the Patient I'd : ")
        found = False
        for index , k in enumerate (self.patients,start=1):
                    if p_id == k[0]:
                        print(f"{index}.Patient's I'd = {k[0]}")
                        print(f"{index}.Patient's Name = {k[1]}")
                        print(f"{index}.Patient's Age = {k[2]}")
                        print(f"{index}.Patient's Contact = {k[3]}")
                        print(f"{index}.Patient's Date of admit = {k[4]}")
                        print(f"{index}.Patient's Date of discharge = {k[5]}")
                        print(f"{index}.Patient's Cause of admit = {k[6]}")
                        print(f"{index}.Patient's Room mumber = {k[7]}")
                        found = True
                        self.patients.remove(k)
                        self.save_patients()
                        break

        if found == False:
            print("No such patient found.")                
                    

    def view_total_patients(self):
        count = 0
        for i in self.patients:
            count += 1
        print(f"There are total {count} patients in Sanjivni.")

hospital = sanjivni()
hospital.load_patients()

while True:
    print("=======SANJIVINI-HOSPITAL======")
    print("1.Press 1 to Add patients.")
    print("2.Press 2 to View patients.")
    print("3.Press 3 to Search patients.")
    print("4.Press 4 to Update patients.")
    print("5.Press 5 to Delete patients.")
    print("6.Press 6 to View Total patients.")
    print("7.Press 7 to Exit programme.")

    try:
        choice = int(input("Please tell your choice : "))
    except ValueError:
        print("Please enter a valid choice.")
        continue

    if choice == 1:
        hospital.add_patients()

    elif choice == 2:
        hospital.view_patients()

    elif choice == 3:
        hospital.search_patients()

    elif choice == 4:
        hospital.update_patients()

    elif choice == 5:
        hospital.delete_patients()

    elif choice == 6:
        hospital.view_total_patients()

    elif choice == 7:
        print("Exiting the programme.")
        break





    



    