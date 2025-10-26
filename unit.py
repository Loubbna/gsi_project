from academicelement import AcademicElement
from module import Module

class Unit(AcademicElement):
    """Represents a teaching unit containing multiple modules."""

    def __init__(self, name, title, modules=None):
        super().__init__(name, title)
        if modules is None:
            modules = []
        self._modules = modules

    def add_module(self, module):
        self._modules.append(module)
    
    def calculate_average(self):
        
        if not self._modules:
            return 0
        
        total = 0
        coef_sum = 0
        
        
        for m in self._modules:
            module_avg = m.calculate_average()
            if module_avg is not None:
                total += module_avg * m.coef
                coef_sum += m.coef
        
        return round(total / coef_sum, 2) if coef_sum > 0 else 0

    def calculate_credits(self):
        if not self._modules:
            return 0

        avg = self.calculate_average()

        if avg >= 10:
            total_credits = sum(m.credit for m in self._modules)
        else:
            total_credits = sum(m.calculate_credits() for m in self._modules)

        return total_credits


if __name__ == "__main__":
    m1 = Module(
        "UEM11",
        "UE Méthodologie",
        coef=1,
        credit=2,
        hours_lecture=1.5,
        continous_percent=50,
        exam_percent=50
    )
    m2 = Module(
        "AABD",
        "Database Architecture and Administration",
        coef=2,
        credit=4,
        hours_tp=1.5,
        continous_percent=40,
        exam_percent=60
    )

    u11 = Unit("UEM11", "UE Méthodologie", [m1, m2])
    m2.set_grade(tp=8, exam=6)

    print("Module average:", m2.name, m2.calculate_average())
    print("Unit average:", u11.calculate_average())
    print("Unit credits:", u11.calculate_credits())
    