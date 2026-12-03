
from datetime import date
from random import choice

from exception import HospitalError
from hospital import Hospital



def show_menu():
    print("\n================== HOSPITAL MANAGEMENT SYSTEM =================")
    
    print("1. Add Patient")
    print("2. Add Doctor")
    print("3. View Patient")
    print("4. View Doctor")
    print("5. Book Appointment")
    print("6. Show Appointment")
    print("7. Exit")
    
def get_number(message):
    """ Number input if wrong ask again"""
    
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("please enter no. only")
            
def main():
    hospital = Hospital()
    while True:
        show_menu()
        choice = input("Choice: ").strip()
        try:
            if choice == "1":
                name = input("Name = ")
                age = get_number("Age = ")
                gender = input("Gender = ")
                disease = input("Disease = ")
                hospital.add_patient(name, age, gender, disease)
                print("Patient Add Successfully")
            elif choice == "2":
                name = input("Name = ")
                age = get_number("Age = ")
                gender = input("Gender = ")
                specialization = input("Specialization = ")
                hospital.add_doctor(name, age, gender, specialization)
                print("Doctor Add Successfully")


            elif choice == "3":
                if not hospital.patients:
                    print("No patient is there")
                for p in hospital.patients:
                    print(p)

            elif choice == "4":
                if not hospital.doctors:
                    print("No doctor is found")
                for doctor in hospital.doctors:
                    print(doctor)

            elif choice == "5":
                p_id = get_number("Patient_Id: ")
                d_id = get_number("Doctor_Id: ")
                date = input("Date(DD-MM-YYYY): ")
                hospital.book_appointment(p_id, d_id, date)
                print("Appointment Book Successfully")

            elif choice == '6':
                details = hospital.get_appointment_details()
                if not details:
                    print("No Appointment Found")
                for line in details:
                    print(line)

            elif choice == "7":
                print("Thank for connecting! Be Happy and Be healthy")
                break
            else:
                print("Wrong Choic Select Between 1-7")

        except HospitalError as e:
            print("Error: ", e)

if __name__ == "__main__":
    main()
            