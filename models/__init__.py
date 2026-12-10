from peewee import SqliteDatabase
from .db import db
from .student import Student
from .equipment import Equipment
from .loan import Loan

# モデルのリストを定義しておくと、後でまとめて登録しやすくなります
MODELS = [
    Student,
    Equipment,
    Loan,
]

# データベースの初期化関数
def initialize_database():
    db.connect()
    db.create_tables(MODELS, safe=True)
    db.close()