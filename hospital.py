
from models import *
from exception import *
class Hospital:
    def __init__(self):
        self.patients = []
        self.doctors = []
        self.appointments = []
        
    # ADD PATIENT
    def add_patient(self, name, age, gender, disease):
        patient = Patient(str(len(self.patients) + 1), name, age, gender, disease)
        self.patients.append(patient)
    
    # ADD DOCTOR
    def add_doctor(self, name, age, gender, specialization):
        doctor = Doctor(str(len(self.doctors) + 1), name, age, gender, specialization)
        self.doctors.append(doctor)
        return doctor
    
    # VIEW PATIENT
    def find_patient(self, patient_id):
        for p in self.patients:
            if p.person_id == str(patient_id):
                return p
        raise PatientNotFoundError(f"Patient Id {patient_id} not found")
    
    # VIEW DOCTOR
    def find_doctor(self, doctor_id):
        for d in self.doctors:
            if d.person_id == str(doctor_id):
                return d
        raise DoctorNotFoundError(f"Doctor Id {doctor_id} not found")
    
    # BOOK APPOINTMENT
    def book_appointment(self, patient_id, doctor_id, date):
        self.find_patient(patient_id)
        self.find_doctor(doctor_id)
        appointment = Appointment(
            str(len(self.appointments) + 1), str(patient_id), str(doctor_id), date
        )
        self.appointments.append(appointment)
        return appointment
    
    # VIEW APPOINTMENT
    def get_appointment_details(self):
        result = []
        for a in self.appointments:
            patient = self.find_patient(a.patient_id)
            doctor = self.find_doctor(a.doctor_id)
            result.append(f"[{a.appointment_id}] {patient.name} Dr. {doctor.name} on {a.date}")
        return result
            
        