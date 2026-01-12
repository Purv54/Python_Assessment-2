class Person:
    def __init__(self, name):
        self.name = name


class Customer(Person):
    def __init__(self, name, phone):
        super().__init__(name)
        self.phone = phone


class Technician(Person):
    def __init__(self, name, specialization):
        super().__init__(name)
        self.specialization = specialization


class Device:
    def __init__(self, model, issue, status="Pending"):
        self.model = model
        self.issue = issue
        self.status = status


class RepairOrder:
    def __init__(self, customer_id, device_model, technician, cost=0):
        self.customer_id = customer_id
        self.device_model = device_model
        self.technician = technician
        self.cost = cost

