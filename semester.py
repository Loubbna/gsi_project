from module import Module
from  unit import Unit
class Semester:
    def __init__(self, name: str, title: str, units: list):
        self.name = name
        self.title = title
        self.__units = units  

    def get_units(self):
        return self.__units

    def calculate_average(self):
        total_average = 0
        total_credits = 0

        for unit in self.__units:
            unit_avg = unit.calculate_average()
            unit_credits = unit.calculate_credits()
            if unit_avg is not None and unit_credits > 0:
              total_average += unit_avg * unit_credits
              total_credits += unit_credits

        return round(total_average / total_credits, 2) if total_credits > 0 else 0

    def calculate_credits(self):
        return sum(unit.calculate_credits() for unit in self.__units)
if __name__ == "__main__":
    m1 = Module("ABD", "Database Administration", coef=2, credit=4)
    m2 = Module("SGBD", "Database Systems", coef=1, credit=3)
    m1.set_grade(tp=12, exam=14)
    m2.set_grade(tp=10, exam=11)

    u1 = Unit("UEM11", "Database Unit", [m1, m2])

    semester1 = Semester("SEM1", "First Semester", [u1])

    print("Semester Average:", semester1.calculate_average())
    print("Semester Credits:", semester1.calculate_credits())