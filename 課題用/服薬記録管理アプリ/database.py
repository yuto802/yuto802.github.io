import sqlite3

# データベースへの保存や読み込みを担当するクラス
class Database:

    # データベースのテーブル作成
    def __init__(self):
        self.connection = sqlite3.connect("data/medication.db") #データベースに接続する
        self.cursor = self.connection.cursor() #SQLを実行するための準備
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            medicine TEXT,
            time TEXT,
            status TEXT
        )
        """) # 服薬記録を保存するためのテーブルを作成

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS medicines (id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT)""") # 薬の名前を保存するテーブルを作成

        self.connection.commit() # データベースへの変更を保存
    
    

    # データベースに記録を保存
    def save_record(self,record):
        self.cursor.execute(
            "INSERT INTO records (date, medicine, time, status) VALUES (?, ?, ?, ?)",
            (record.date.strftime("%Y/%m/%d"), record.medicine.name, record.time, record.status)
        ) # recordsテーブルに、服薬記録を保存する。
        self.connection.commit()
        return self.cursor.lastrowid

    

    # データベースに薬を保存
    def save_medicine(self, medicine):
        self.cursor.execute(
            "INSERT INTO medicines (name) VALUES (?)",
            (medicine.name,)
        ) # 薬の名前をmedicinesテーブルに保存
        self.connection.commit()

    # データベースから薬を削除する
    def delete_medicine(self, medicine):
        self.cursor.execute(
            "DELETE FROM medicines WHERE name = ?",
            (medicine.name,)
        ) # 薬の名前をmedicinesテーブルから削除
        self.connection.commit()

    # データベースから服薬記録を削除する
    def delete_record(self,id):
        self.cursor.execute(
            "DELETE FROM records WHERE id = ?",
            (id,)
        )
        self.connection.commit()


    # データベースから服薬記録を取得
    def get_records(self):
        self.cursor.execute("SELECT * FROM records")
        return self.cursor.fetchall() # データベースから服薬記録を読み込む


    # データベースから薬の名前を取得
    def get_medicines(self):
        self.cursor.execute("SELECT * FROM medicines")
        return self.cursor.fetchall() # データベースから薬の名前を読み込む
        