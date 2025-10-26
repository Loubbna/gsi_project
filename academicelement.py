from abc import abstractmethod

class AcademicElement:
    """Abstract base class for academic entities (Module, Unit, Semester, etc.)."""

    def __init__(self, name, title):
        self.name = name
        self.title = title
        self._WEEKS = 15  # Encapsulation: private attribute
        self.coef = 0
        self.credit = 0

        # Workload distribution (volume horaire)
        self.hours_lecture = 0
        self.hours_td = 0
        self.hours_tp = 0
    def set_grade(self, tp=None, td=None, exam=None):
         if tp is not None:
            self._grades["tp"] = tp
         if td is not None:
            self._grades["td"] = td
         if exam is not None:
            self._grades["exam"] = exam

    @abstractmethod
    def calculate_average(self):
        tp = self._grades.get("tp", 0)
        td = self._grades.get("td", 0)
        exam = self._grades.get("exam", 0)

    
        continuous_part = (tp + td) / 2 if tp and td else tp or td
        return (continuous_part * self.evaluation_continous_percent / 100) + \
               (exam * self.evaluation_exam_percent / 100)
    
    @abstractmethod
    def calculate_credits(self):
        """Abstract method to be implemented by subclasses."""
        return self.credit if self.calculate_average() >= 10 else 0

