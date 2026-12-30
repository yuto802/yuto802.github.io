from models import db,User
from flask import Blueprint, render_template
from application.users.forms import UserForm
from flask import redirect, url_for

# 利用者の管理用Blueprint
users_bp = Blueprint('users', __name__, url_prefix='/users')

# 利用者一覧ページ
@users_bp.route('/', methods=['GET'])
def user_list():
    # HTMLとPythonのデータ調整
    users = User.query.all()
    return render_template('users/list.html', users=users)

# 利用者の新規登録
@users_bp.route('/new', methods=['GET','POST'])
def new_user():
    # list.htmlのUserFormを入手
    form = UserForm()
    if form.validate_on_submit():
        # formsの値を入手
        user = User(
                    name=form.name.data,
                    email=form.email.data,
                    )
        
        # データベースに追加
        db.session.add(user)
        db.session.commit()
                    
        return redirect(url_for('users.user_list'))
    return render_template('users/new.html', form=form)

    
# 利用者の編集
@users_bp.route('/edit/<int:user_id>', methods=['GET','POST'])
def edit_user(user_id):
    # フォーム作成と編集
    user = User.query.get_or_404(user_id)
    form = UserForm(obj=user)
    if form.validate_on_submit():
        form.populate_obj(user)
        db.session.commit()
        return redirect(url_for('users.user_list'))
    # フォームの表示
    return render_template('users/new.html',form=form, is_edit=True)

# 利用者の削除
@users_bp.route('/delete/<int:user_id>', methods=['POST'])
def delete_user(user_id):
    # 削除
    user = User.query.get_or_404(user_id)
    db.session.delete(user)
    db.session.commit()
    return redirect(url_for('users.user_list'))