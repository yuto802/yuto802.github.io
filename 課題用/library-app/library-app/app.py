from flask import Flask, render_template
from models import db #form file import 定義
from flask import Blueprint
from application.books.views import books_bp
from application.users.views import users_bp
from application.borrow.views import borrow_bp

# アプリオブジェクトを生成
app = Flask(__name__)

# ホーム画面へ
@app.route('/')
def home():
    return render_template('home.html')

# 貸出状態表示フィルター
@app.template_filter('borrowed_status')
def borrow_status(returned_date):
    # 返却日が無いか
    if returned_date is None:
        return '貸出中'
    return '返却済み'

# WTForms用の秘密鍵
app.config['SECRET_KEY'] = 'dev-secret-key'
# modelsのdbの読み込み
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///library.db'
db.init_app(app)
# Blueprintの登録
app.register_blueprint(books_bp)
app.register_blueprint(users_bp)
app.register_blueprint(borrow_bp)
#テーブル作成
with app.app_context():
    db.create_all()

#アプリ起動
if __name__ == '__main__':
    app.run()