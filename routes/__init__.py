
from .student import student_bp
from .equipment import equipment_bp
from .loan import loan_bp

# Blueprintをリストとしてまとめる
blueprints = [
    student_bp,
    equipment_bp,
    loan_bp
]
