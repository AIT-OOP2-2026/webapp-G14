from flask import Blueprint, render_template, request, redirect, url_for
from models import Order, User, Equipment
from datetime import datetime

# Blueprintの作成
order_bp = Blueprint('order', __name__, url_prefix='/orders')


@order_bp.route('/')
def list():
    orders = Order.select()
    return render_template('order_list.html', title='注文一覧', items=orders)


@order_bp.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        user_id = request.form['user_id']
        equipment_id = request.form['equipment_id']
        order_date = datetime.now()
        Order.create(user=user_id, equipment=equipment_id, order_date=order_date)
        return redirect(url_for('order.list'))
    
    users = User.select()
    equipments = Equipment.select()
    return render_template('order_add.html', users=users, equipments=equipments)


@order_bp.route('/edit/<int:order_id>', methods=['GET', 'POST'])
def edit(order_id):
    order = Order.get_or_none(Order.id == order_id)
    if not order:
        return redirect(url_for('order.list'))

    if request.method == 'POST':
        order.user = request.form['user_id']
        order.equipment = request.form['equipment_id']
        order.save()
        return redirect(url_for('order.list'))

    users = User.select()
    equipments = Equipment.select()
    return render_template('order_edit.html', order=order, users=users, equipments=equipments)
