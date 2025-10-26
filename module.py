from academicelement import AcademicElement

class Module(AcademicElement):
   

    def __init__(
        self,
        name: str = "",  # module code
        title: str = "",
        coef: int = 1,
        credit: int = 1,
        hours_lecture: float = 1.5,
        hours_td: float = 0,
        hours_tp: float = 0,
        teaching_mode: str = "In-person",  # "Distance" or "In-person"
        continous_percent: int = 40,
        exam_percent: int = 60
    ):
        super().__init__(name, title)
        self.coef = coef
        self.credit = credit

        # Workload distribution (volume horaire)
        self.hours_lecture = hours_lecture
        self.hours_td = hours_td
        self.hours_tp = hours_tp

        # Teaching and evaluation mode
        self.teaching_mode = teaching_mode  # "Distance" or "In-person"
        self.continous_percent = continous_percent
        self.exam_percent = exam_percent

        # Total hours x semesters
        self.total_hours = self._WEEKS * (self.hours_lecture + self.hours_td + self.hours_tp)

       
        self._grades = {"tp": None, "td": None, "exam": None}

    # Encapsulation: controlled access to grades
    def set_grade(self, tp=None, td=None, exam=None):
        if tp is not None:
            self._grades["tp"] = tp
        if td is not None:
            self._grades["td"] = td
        if exam is not None:
            self._grades["exam"] = exam

    def calculate_average(self):
        """Calculate the module average based on available grades."""
        tp = self._grades.get("tp")
        td = self._grades.get("td")
        exam = self._grades.get("exam")
        
        # If no grades are set, return None
        if tp is None and td is None and exam is None:
            return None
        
        # Collect continuous evaluation grades (TP and TD)
        continuous_grades = []
        if tp is not None:
            continuous_grades.append(tp)
        if td is not None:
            continuous_grades.append(td)
        
        # Case 1: Only exam grade exists (n td or tp) 
        if not continuous_grades and exam is not None:
            return round(exam, 2)  # Exam counts as 100%
        
        # Case 2: Only continuous grades exist (no exam)
        if continuous_grades and exam is None:
            continuous_avg = sum(continuous_grades) / len(continuous_grades)
            return round(continuous_avg, 2)  # Continuous counts as 100%
        
        # Case 3: Both continuous and exam grades exist
        continuous_avg = sum(continuous_grades) / len(continuous_grades)
        continuous_weight = self.continous_percent / 100
        exam_weight = self.exam_percent / 100
        
        average = (continuous_avg * continuous_weight) + (exam * exam_weight)
        return round(average, 2)

    def calculate_credits(self):
        """Calculate credits earned based on the module average."""
        avg = self.calculate_average()
        
        # If no grade yet, no credits earned
        if avg is None:
            return 0
        
        #
        if avg >= 10:
            return self.credit
        
       
        return 0

    def summary(self):
        """Return a short textual description of the module."""
        return (
            f"Module: {self.title} ({self.name})\n"
            f"Coefficient: {self.coef}, Credits: {self.credit}\n"
            f"Hours: total {self.total_hours}, {self.hours_lecture} Lecture, "
            f"{self.hours_td} TD, {self.hours_tp} TP\n"
            f"Teaching mode: {self.teaching_mode}, "
            f"Evaluation mode: Continuous: {self.continous_percent}%, "
            f"Exam: {self.exam_percent}%"
        )


