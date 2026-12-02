
class Patient:
    totalPatients = 0

    
    def __init__(self, name="Unknown", age=0, bloodPressure=120):
        self.name = name
        self.age = age
        self.__bloodPressure = 0
        self.setBloodPressure(bloodPressure)
        Patient.totalPatients += 1

    
    @classmethod
    def copyPatient(cls, other):
        return cls(other.name, other.age, other.__bloodPressure)

   
    @staticmethod
    def patientCount():
        print("Total Patients:", Patient.totalPatients)

    def getBloodPressure(self):
        return self.__bloodPressure

    
    def setBloodPressure(self, bloodPressure):
        if bloodPressure > 0:
            self.__bloodPressure = bloodPressure
        else:
            print("Invalid blood pressure")

    def display(self):
        print("Patient Name:", self.name)
        print("Age:", self.age)
        print("Blood Pressure:", self.__bloodPressure)

    
    def logSymptom(self, symptom, value=None):
        print("Symptom:", symptom)

        if value is None:
            pass
        elif isinstance(value, int):
            print("Severity:", str(value) + "/10")
        elif isinstance(value, float):
            print("Temperature:", value)

   
    def bookAppointment(self, doctor, date):
        appointment = Appointment(self, doctor, date)
        print(self.name, "booked an appointment.")
        return appointment



class Doctor:

    def __init__(self, name, specialization, age):
        self.name = name
        self.specialization = specialization
        self.age = age
        self.hospitalId = 101

    def login(self):
        print("Doctor logged in")

    def updateRecord(self):
        print("Updating general doctor record")

    def hospitalRules(self):
        print("Follow hospital rules")

    def display(self):
        print("Doctor Name:", self.name)
        print("Specialization:", self.specialization)
        print("Age:", self.age)



class Cardiologist(Doctor):

    def login(self):
        print("Cardiologist logged in")

   
    def updateRecord(self):
        super().updateRecord()
        print("Updating cardiology-specific record")

    def performHeartCheckup(self):
        print("Performing heart checkup")



class Appointment:

    def __init__(self, patient, doctor, date):
        self.patient = patient
        self.doctor = doctor
        self.date = date

    def displayDetails(self):
        print("--- Appointment Details ---")
        print("Patient:", self.patient.name)
        print("Doctor:", self.doctor.name)
        print("Specialization:", self.doctor.specialization)
        print("Date:", self.date)

if __name__ == "__main__":

    
    p1 = Patient()

    p1.display()
    p1.logSymptom("Headache")
    p1.logSymptom("Fever", 7)
    p1.logSymptom("Fever", 102.5)

    p2 = Patient("Sathvik", 21, 120)

    p3 = Patient.copyPatient(p2)

    p2.setBloodPressure(130)
    print("Updated BP:", p2.getBloodPressure())

    Patient.patientCount()

   
    doctor1 = Doctor("Dr.Trivikram", "Cardiology", 56)

    appointment = p2.bookAppointment(doctor1, "2026-12-05")

    appointment.displayDetails()

    
    cardiologist = Cardiologist("Dr.Kumar", "Cardiology", 45)

    cardiologist.display()
    cardiologist.login()
    cardiologist.updateRecord()
    cardiologist.performHeartCheckup()

   
    cardiologist.hospitalRules()

    print("Hospital ID:", cardiologist.hospitalId)
