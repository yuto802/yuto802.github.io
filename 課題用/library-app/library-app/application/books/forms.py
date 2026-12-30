from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, SubmitField
from wtforms.validators import DataRequired

# 登録欄(空欄禁止)
class BookForm(FlaskForm):
    title = StringField('タイトル', validators=[DataRequired()])
    author = StringField('著者', validators=[DataRequired()])
    genre = StringField('ジャンル', validators=[DataRequired()])
    stock = IntegerField('在庫数', validators=[DataRequired()])
    submit = SubmitField('登録')
    