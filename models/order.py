from peewee import Model, ForeignKeyField, DateTimeField
from .db import db
from .user import User
from .equipment import Equipment

class Order(Model):
    user = ForeignKeyField(User, backref='orders')
    Equipment = ForeignKeyField(Equipment, backref='orders')
    order_date = DateTimeField()

    class Meta:
        database = db
