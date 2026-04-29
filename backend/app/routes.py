from flask import Blueprint, request, jsonify, session
from app import db
from app.models import User, Note, Todo
from app.utils import login_required

main_bp = Blueprint('main', __name__)


@main_bp.route('/api/register', methods=['POST'])
def register():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    email = data.get('email', '')
    
    if not username or not password:
        return jsonify({'code': 400, 'message': '用户名和密码不能为空'}), 400
    
    if User.query.filter_by(username=username).first():
        return jsonify({'code': 400, 'message': '用户名已存在'}), 400
    
    user = User(username=username, password=password, email=email)
    db.session.add(user)
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '注册成功'})


@main_bp.route('/api/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    
    if not username or not password:
        return jsonify({'code': 400, 'message': '用户名和密码不能为空'}), 400
    
    user = User.query.filter_by(username=username, password=password).first()
    if not user:
        return jsonify({'code': 400, 'message': '用户名或密码错误'}), 400
    
    session['user_id'] = user.id
    session['username'] = user.username
    
    return jsonify({
        'code': 200,
        'message': '登录成功',
        'data': user.to_dict()
    })


@main_bp.route('/api/logout', methods=['POST'])
def logout():
    session.clear()
    return jsonify({'code': 200, 'message': '退出登录成功'})


@main_bp.route('/api/user/info', methods=['GET'])
@login_required
def get_user_info():
    user_id = session['user_id']
    user = User.query.get(user_id)
    if not user:
        return jsonify({'code': 404, 'message': '用户不存在'}), 404
    
    return jsonify({
        'code': 200,
        'data': user.to_dict()
    })


@main_bp.route('/api/notes', methods=['GET'])
@login_required
def get_notes():
    user_id = session['user_id']
    notes = Note.query.filter_by(user_id=user_id).order_by(Note.created_at.desc()).all()
    return jsonify({
        'code': 200,
        'data': [note.to_dict() for note in notes]
    })


@main_bp.route('/api/notes', methods=['POST'])
@login_required
def create_note():
    data = request.json
    title = data.get('title')
    content = data.get('content')
    
    if not title or not content:
        return jsonify({'code': 400, 'message': '标题和内容不能为空'}), 400
    
    note = Note(title=title, content=content, user_id=session['user_id'])
    db.session.add(note)
    db.session.commit()
    
    return jsonify({
        'code': 200,
        'message': '笔记创建成功',
        'data': note.to_dict()
    })


@main_bp.route('/api/notes/<int:note_id>', methods=['PUT'])
@login_required
def update_note(note_id):
    note = Note.query.get(note_id)
    if not note or note.user_id != session['user_id']:
        return jsonify({'code': 404, 'message': '笔记不存在'}), 404
    
    data = request.json
    if 'title' in data:
        note.title = data['title']
    if 'content' in data:
        note.content = data['content']
    
    db.session.commit()
    
    return jsonify({
        'code': 200,
        'message': '笔记更新成功',
        'data': note.to_dict()
    })


@main_bp.route('/api/notes/<int:note_id>', methods=['DELETE'])
@login_required
def delete_note(note_id):
    note = Note.query.get(note_id)
    if not note or note.user_id != session['user_id']:
        return jsonify({'code': 404, 'message': '笔记不存在'}), 404
    
    db.session.delete(note)
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '笔记删除成功'})


@main_bp.route('/api/todos', methods=['GET'])
@login_required
def get_todos():
    user_id = session['user_id']
    todos = Todo.query.filter_by(user_id=user_id).order_by(Todo.created_at.desc()).all()
    return jsonify({
        'code': 200,
        'data': [todo.to_dict() for todo in todos]
    })


@main_bp.route('/api/todos', methods=['POST'])
@login_required
def create_todo():
    data = request.json
    title = data.get('title')
    
    if not title:
        return jsonify({'code': 400, 'message': '标题不能为空'}), 400
    
    todo = Todo(title=title, user_id=session['user_id'])
    db.session.add(todo)
    db.session.commit()
    
    return jsonify({
        'code': 200,
        'message': '待办事项创建成功',
        'data': todo.to_dict()
    })


@main_bp.route('/api/todos/<int:todo_id>', methods=['PUT'])
@login_required
def update_todo(todo_id):
    todo = Todo.query.get(todo_id)
    if not todo or todo.user_id != session['user_id']:
        return jsonify({'code': 404, 'message': '待办事项不存在'}), 404
    
    data = request.json
    if 'title' in data:
        todo.title = data['title']
    if 'completed' in data:
        todo.completed = data['completed']
    
    db.session.commit()
    
    return jsonify({
        'code': 200,
        'message': '待办事项更新成功',
        'data': todo.to_dict()
    })


@main_bp.route('/api/todos/<int:todo_id>', methods=['DELETE'])
@login_required
def delete_todo(todo_id):
    todo = Todo.query.get(todo_id)
    if not todo or todo.user_id != session['user_id']:
        return jsonify({'code': 404, 'message': '待办事项不存在'}), 404
    
    db.session.delete(todo)
    db.session.commit()
    
    return jsonify({'code': 200, 'message': '待办事项删除成功'})
