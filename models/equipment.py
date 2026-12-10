from peewee import Model, CharField, DecimalField
from .db import db

class Equipment(Model):
    equipment_id = DecimalField()
    equipment_name = CharField()
    total_quantity = DecimalField()
    available_quantity = DecimalField()

    class Meta:
        database = db