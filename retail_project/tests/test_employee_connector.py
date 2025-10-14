from retail_project.connectors.employee_connector import EmployeeConnector

ec=EmployeeConnector()
ec.connect()
em=ec.login(email="obama@gmail.com",password="123")
if em==None:
    print("Login Failed")
else:
    print("Login Successful")
    print(em)