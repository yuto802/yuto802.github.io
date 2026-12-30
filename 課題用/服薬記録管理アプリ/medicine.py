# 薬の情報を管理するクラス
class Medicine:
    
    # 薬の名前を設定
    def __init__(self, name):
        self.name = name # nameに入っている薬の名前をMedicineクラスで使えるようにする

    # printでMedicineを表示したときに薬の名前を表示
    def __str__(self):
        return self.name