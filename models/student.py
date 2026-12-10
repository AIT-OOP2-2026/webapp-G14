from peewee import Model, AutoField, CharField, IntegerField
from .db import db


class Student(Model):
    student_id = AutoField()   # 学生ID（自動で連番）
    name = CharField()         # 氏名
    grade = IntegerField()     # 学年（1〜4）

    class Meta:
        database = db
        table_name = 'student'