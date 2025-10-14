class Employee:
    def __init__(self, ID=None, EmployeeCode=None, Name=None, Phone=None, Email=None, IsDeleted=None, Password=None):
        self.ID = ID
        self.EmployeeCode = EmployeeCode
        self.Name = Name
        self.Phone = Phone
        self.Email = Email
        self.IsDeleted = IsDeleted
        self.Password = Password
    def __str__(self):
        info = "{}\t{}\t{}\t{}\t{}\t{}".format(self.ID, self.Name, self.Phone, self.Email, self.IsDeleted,
                                               self.Password)
        return info