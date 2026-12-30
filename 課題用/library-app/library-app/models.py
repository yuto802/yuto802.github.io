from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class User(db.Model):
    user_id = db.Column(db.Integer, primary_key=True,nullable=False)
    name = db.Column(db.String(100),nullable=False)
    email = db.Column(db.String(100),nullable=False,unique=True)
    
# 2. 本テーブル
class Book(db.Model):
    book_id = db.Column(db.Integer, primary_key=True,nullable=False)
    title = db.Column(db.String(100),nullable=False)
    author = db.Column(db.String(100),nullable=False)
    genre = db.Column(db.String(100),nullable=False)
    stock = db.Column(db.Integer, nullable=False)

# 3. 貸出管理テーブル
class Borrow(db.Model):
    borrows_id = db.Column(db.Integer, primary_key=True,nullable=False)
    user_id = db.Column(db.Integer,db.ForeignKey('user.user_id'),nullable=False)
    book_id = db.Column(db.Integer,db.ForeignKey('book.book_id'),nullable=False)
    #借りた日(空欄可能)
    borrowed_date= db.Column(db.DateTime,nullable=False)
    #返した日(空欄不可)
    returned_date = db.Column(db.DateTime,nullable=True)
    