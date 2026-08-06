

class user:
    def __init__(self, Fname: str, Lname: str, Age: int, Gender: str):
        self.Fname = Fname
        self.Lname = Lname
        self.Age = Age
        self.Gender = Gender

  
    def full_details(self):
       
        if self.Gender =="male":
            print(f"Mr. {self.Fname} {self.Lname} ")
        else:
            print(f"Ms. {self.Fname} {self.Lname} ")
        return f"Full Name: {self.Fname} {self.Lname}, Age: {self.Age}, Gender: {self.Gender}"    

  
user1 = user("gamal", "ahmed", 50, "male")
user2 = user("sara", "mohamed", 30, "female")
print(user1.full_details())
print(user2.full_details())

