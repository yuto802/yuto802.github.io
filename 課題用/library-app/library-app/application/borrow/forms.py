from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField ,SelectField
from wtforms.validators import DataRequired

# 登録欄(空欄禁止)
class BorrowForm(FlaskForm):
    user_id = SelectField('借りる人', validators=[DataRequired()])
    book_id = SelectField('借りる本', validators=[DataRequired()])
    submit = SubmitField('登録')