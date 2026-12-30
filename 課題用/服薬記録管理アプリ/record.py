# 1回分の服薬記録（日付、薬、時間帯、服薬状態）を管理するクラス
class Record:

    # 日付、薬、時間帯、服薬状態を設定する
    def __init__(self, date, medicine, time, status,id=None):
        
        self.id = id
        # 日付、薬、時間帯、服薬状態をそれぞれ記録として保存
        self.date = date
        self.medicine = medicine
        self.time = time
        self.status = status