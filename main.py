from semester import Semester
from module import Module
from unit import Unit

if __name__ == "__main__":
    m1 = Module("F111", "Réseaux des couches basses", coef=3, credit=6)
    m2 = Module("F112", "Algorithmique Avancée et Complexité", coef=2, credit=4)
    m3 =  Module("F121","systeme d'exploitation", coef=2,credit=4)
    m4 = Module("F122","architecture moderne des ordinateurs", coef=2, credit=4)
    m5 =Module("M111","architecture des base des données", coef=2, credit=4)
    m6 =Module("M112","methode et technologie d'implemetation", coef=2, credit=5)
    m7 = Module("M121"," systeme communication vocaux et video", coef=2, credit=2)
    m8 = Module("T111","cloud computing", coef=1, credit=1)

    m1.set_grade(tp=12,td=13, exam=14)
    m2.set_grade(td=10, exam=11)
    m3.set_grade(td=13, exam=15)
    m4.set_grade(tp=15, exam=10)
    m5.set_grade(tp=14, exam=15)
    m6.set_grade(tp=11, exam=12)
    m7.set_grade(tp=15, exam=14)
    m8.set_grade(exam=16)
   



    u1 = Unit("UEF11", "UE fondamentales", [m1, m2])
    u2 = Unit("UEF12", "UE fondamentales", [m3, m4])
    u3 = Unit("UEM11", "UE méthodologiques", [m5, m6])
    u4 = Unit("UED11", "UE découverte", [m7])
    u5 = Unit("UET11", "UE Transversale", [m8])

    semester1 = Semester("SEM1", "First Semester", [u1,u2,u3,u4,u5])
     #semestre 2 implementation
    m9= Module("F211", "Les Middlewares  pour les systèmes répartis", coef=3, credit=6)
    m10 = Module("F212", "Modélisation et Architectures logicielles", coef=2, credit=4)
    m11=  Module("UF221","Réseaux de la couche IP", coef=9,credit=6)
    m12 = Module("UF222","Introduction au Machine Learning", coef=2, credit=4)
    m13 =Module("M211","Infographie", coef=2, credit=4)
    m14 =Module("M212" ,"Gestion de l'incertain", coef=2, credit=3)
    m15 = Module("D211","Internet of Things", coef=2, credit=2)
    m16 = Module("T211","Cybercriminalité", coef=1, credit=1)
    #unitées inmplementation
    u6 = Unit("UEF11", "UE fondamentales", [m9, m10])
    u7 = Unit("UEF12", "UE fondamentales", [m11,m12])
    u8 = Unit("UEM11", "UE méthodologiques", [m13 ,m14])
    u9 = Unit("UED11", "UE découverte", [m15])
    u10 = Unit("UET11", "UE Transversale", [m16])
    semester2 = Semester("SEM2", "Second Semester", [u6,u7,u8,u9,u10])


    print("Semester Average:", semester1.calculate_average())
    print("Semester Credits:", semester1.calculate_credits())
    print ("Unit 1 Average:", u1.calculate_average())
    print ("Unit 2 Average:", u2.calculate_average())
    print ("Unit 3 Average:", u3.calculate_average())
    print ("Unit 4 Average:", u4.calculate_average())
    print ("Unit 5 Average:", u5.calculate_average())
    print ("cloud Average:", m8.calculate_average())
    #printing second semester details
    m9.set_grade(tp=12,td=13, exam=14)
    m10.set_grade(td=10, exam=11)
    m11.set_grade(td=13, exam=15)
    m12.set_grade(tp=15, exam=10)
    m13.set_grade(tp=14, exam=15)
    m14.set_grade(tp=11, exam=12)           
    m15.set_grade(tp=15, exam=14)
    m16.set_grade(exam=10)
   #calculate second semester average
    print("Semester 2 Average:", semester2.calculate_average())
    print("Semester 2 Credits:", semester2.calculate_credits())
