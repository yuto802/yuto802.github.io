from models import db, User, Book, Borrow
from flask import Blueprint, render_template, redirect, url_for
from application.borrow.forms import BorrowForm
from datetime import datetime

# 利用者の管理用Blueprint
borrow_bp = Blueprint('borrow', __name__, url_prefix='/borrow')

# 利用者一覧ページ
@borrow_bp.route('/', methods=['GET'])
def borrow_list():
    # HTMLとPythonのデータ調整
    # 返却記録が無いものを全て表示
    borrows = Borrow.query.filter_by(returned_date=None).all()
    return render_template('borrow/list.html', borrow=borrows)

# 貸出記録の新規作成
@borrow_bp.route('/new', methods=['GET','POST'])
def new_borrow():
    # list.htmlのBorrowFormを入手
    form = BorrowForm()
    # 登録済のuserとbookを全て表示
    form.user_id.choices = [(u.user_id, u.name) for u in User.query.all()]
    form.book_id.choices = [(b.book_id, b.title) for b in Book.query.all()]
    if form.validate_on_submit():
        
        # 選択された本の在庫を減らす
        book = Book.query.get(form.book_id.data)
        if book.stock <= 0:
            return render_template('borrow/new.html',form=form,error='この本は在庫切れです')
        book.stock -=1
        
        # formsの値を入手
        borrow = Borrow(
            user_id=form.user_id.data,
            book_id=form.book_id.data,
            borrowed_date=datetime.now()
        )
                
        
        # データベースに追加・保存
        db.session.add(borrow)
        db.session.commit()
                    
        return redirect(url_for('borrow.borrow_list'))
    return render_template('borrow/new.html', form=form)

# 返却記録をつける
@borrow_bp.route('/return/<int:borrow_id>', methods=['POST'])
def return_borrow(borrow_id):
    # 返却日時を記録
    borrow = Borrow.query.get_or_404(borrow_id)
    if borrow.returned_date is not None:
        return redirect(url_for('borrow.borrow_list'))
    borrow.returned_date = datetime.now()
    book=Book.query.get(borrow.book_id)
    book.stock +=1
    db.session.commit()
    return redirect(url_for('borrow.borrow_list'))