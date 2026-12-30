from models import db,Book
from flask import Blueprint, render_template
from application.books.forms import BookForm
from flask import redirect, url_for


# 本の管理用Blueprint
books_bp = Blueprint('books', __name__, url_prefix='/books')

# 本の一覧ページ
@books_bp.route('/', methods=['GET'])
def book_list():
    # HTMLとPythonのデータ調整
    books = Book.query.all()
    return render_template('books/list.html', books=books)

# 本の新規登録
@books_bp.route('/new', methods=['GET','POST'])
def new_book():
    # list.htmlのBookFormを入手
    form = BookForm()
    if form.validate_on_submit():
        # formsの値を入手
        book = Book(
                    title=form.title.data,
                    author=form.author.data,
                    genre=form.genre.data,
                    stock=form.stock.data
                    )
        
        # データベースに追加
        db.session.add(book)
        db.session.commit()
                    
        return redirect(url_for('books.book_list'))
    return render_template('books/new.html', form=form)

    
# 本の編集
@books_bp.route('/edit/<int:book_id>', methods=['GET','POST'])
def edit_book(book_id):
    # フォーム作成と編集
    book = Book.query.get_or_404(book_id)
    form = BookForm(obj=book)
    if form.validate_on_submit():
        form.populate_obj(book)
        db.session.commit()
        return redirect(url_for('books.book_list'))
    # フォームの表示
    return render_template('books/new.html',form=form, is_edit=True)

# 本の削除
@books_bp.route('/delete/<int:book_id>', methods=['POST'])
def delete_book(book_id):
    # 削除
    book = Book.query.get_or_404(book_id)
    db.session.delete(book)
    db.session.commit()
    return redirect(url_for('books.book_list'))