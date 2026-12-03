

from exception import InvalidInputError


class Person:
    """ Base class: Doctor and Patient inherit from this class """
    
    def __init__(self, person_id, name, age, gender):
        if not person_id.strip():
            raise InvalidInputError("Person ID cannot be empty.")

        if not name.strip():
            raise InvalidInputError("Name cannot be empty.")
        
        if age <= 0 or age > 100:
            raise InvalidInputError("Age must be between 1 and 100.")
        
        if not gender.strip():
            raise InvalidInputError("Gender cannot be empty.")
        
        self.person_id = person_id
        self.name = name
        self.age = age
        self.gender = gender
        
class Patient(Person):
    """ Patient class inherits from Person """
    
    def __init__(self, person_id, name, age, gender, disease):
        super().__init__(person_id, name, age, gender)
        if not disease.strip():
            raise InvalidInputError("Disease cannot be empty.")
        self.disease = disease
        
        def __str__(self):
            return f"Patient[ID: {self.person_id}, Name: {self.name}, Age: {self.age}, Gender: {self.gender}, Disease: {self.disease}]"
        
class Doctor(Person):      
    """ Doctor class inherits from Person """
    
    def __init__(self, person_id, name, age, gender, specialization):
        super().__init__(person_id, name, age, gender)
        if not specialization.strip():
            raise InvalidInputError("Specialization cannot be empty.")
        self.specialization = specialization
        
        def __str__(self):
            return f"Doctor[ID: {self.person_id}, Name: {self.name}, Age: {self.age}, Gender: {self.gender}, Specialization: {self.specialization}]"
        
class Appointment:
    """ Appointment class to manage appointments between patients and doctors """
    
    def __init__(self, appointment_id, patient_id, doctor_id, date):
        if not appointment_id.strip():
            raise InvalidInputError("Appointment ID cannot be empty.")
        
        if not patient_id.strip():
            raise InvalidInputError("Appointment ID cannot be empty.")
        
        if not doctor_id.strip():
            raise InvalidInputError("Appointment ID cannot be empty.")
        
        if not date.strip():
            raise InvalidInputError("Date cannot be empty.")
        
        self.appointment_id = appointment_id
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.date = date
        
    def __str__(self):
        return f"Appointment[ID: {self.appointment_id}, Patient: {self.patient.name}, Doctor: {self.doctor.name}, Date: {self.date}]"
    
