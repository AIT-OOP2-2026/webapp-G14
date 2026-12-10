from peewee import Model, AutoField, ForeignKeyField, DateField
from .db import db
from .student import Student
from .equipment import Equipment

class Loan(Model):
    loan_id = AutoField()
    student = ForeignKeyField(Student, column_name='student_id', backref='loans')
    equipment = ForeignKeyField(Equipment, column_name='equipment_id', backref='loans')
    loan_date = DateField()
    return_date = DateField(null=True)

    class Meta:
        database = db
        table_name = 'loan'
