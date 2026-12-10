
from .user import user_bp
from .student import student_bp
from .product import product_bp
from .loan import loan_bp
from .order import order_bp

# Blueprintをリストとしてまとめる
blueprints = [
    user_bp,
    student_bp,
    product_bp,
    order_bp,
    loan_bp
]
