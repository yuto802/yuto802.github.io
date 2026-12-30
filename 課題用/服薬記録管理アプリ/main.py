# クラスを読み込み
from medicine import Medicine
from record import Record
from csv_exporter import CSVExporter
from database import Database

# 必要な機能を読み込み
from datetime import datetime

# リストの作成
records = []
medicines = []

# データベースの準備
db= Database()
saved_records = db.get_records()
saved_medicines = db.get_medicines()

# データベースから薬を読み込み
for row in saved_medicines:
    # データベースから読み込んだ薬をmedicinesに入れる
    id, name = row # データベースから薬のidと名前を取り出す
    medicine = Medicine(name)
    medicines.append(medicine)

# データベースから服薬記録を読み込み
for row in saved_records:
    # データベースから読み込んだ服薬記録をrecordsに入れる
    record_id, date, medicine, time, status = row
    medicine = Medicine(medicine)
    date = datetime.strptime(date, "%Y/%m/%d")
    record = Record(date, medicine, time, status,record_id) # 変数recordにそれぞれの記録を保存
    records.append(record)

# メニューを表示して処理を繰り返す
while True:
    print("服薬記録管理アプリ")
    print("")
    print("1. 服薬記録をつける")
    print("2. 服薬記録を見る")
    print("3. 薬を管理する")
    print("4. CSVファイルに出力する")
    print("5. 終了")
    choice = input("番号を入力してください：")

    # 服薬記録をつける
    if choice=="1":
        print("服薬記録をつけます")
        year = input("年を入力してください：")
        month = input("月を入力してください：")
        day = input("日を入力してください：")

        try:# datetimeで正しい日付の場合
            date = datetime(int(year), int(month), int(day))
            print(date)
        except ValueError: #datetimeで正しくない日付の場合
            print("正しい日付を入力してください")
            continue

        print("薬を選んでください")
        if len(medicines) == 0: # 登録されている薬の数が0か確認
            print("薬が登録されていません")
            continue
        else: 
            for i, medicine in enumerate(medicines, start=1):
                # 登録されている薬に番号をつけて表示する
                print(i, medicine)
            try:
                medicine_choice = input("番号を入力してください：")
                medicine = medicines[int(medicine_choice) - 1] # 入力した番号の薬を選ぶ
            except (ValueError,IndexError):
                print("正しい番号を入力してください")
                continue

        print("時間帯を選んでください")
        print("1. 朝")
        print("2. 昼")
        print("3. 夜")
        time = input("番号を入力してください：")
        if time=="1":
            print("朝を選択しました")
            time_text = "朝"
        elif time=="2":
            print("昼を選択しました")
            time_text = "昼"
        elif time=="3":
            print("夜を選択しました")
            time_text = "夜"
        else:
            print("正しい番号を入力してください")
            continue
        print(time_text)

        print("服薬状態を選んでください")
        print("1. 飲んだ")
        print("2. 飲んでいない")
        print("3. 記録しない")
        status = input("番号を入力してください：")
        if  status=="1":
            print("飲んだ")
            status_text = "○"
        elif status=="2":
            print("飲んでいない")
            status_text = "×"
        elif status=="3":
            print("記録しない")
            status_text = "―"
        else:
            print("正しい番号を入力してください")
            continue
        
        print(status_text)
        record = Record(date, medicine, time_text, status_text) #服薬記録を作る
        print(record.date.strftime("%Y/%m/%d"), 
              record.medicine, 
              record.time, 
              record.status
              )
        record.id= db.save_record(record) # DBが作ったidをrecordに入れる
        records.append(record) # 服薬記録をリストに追加する
        
        print("メモを入力しますか？")
        print("1.入力する")
        print("2.入力しない")
        memo_choice = input()
        if memo_choice=="1":
            memo = input("メモを入力してください：")

            with open("memo.txt","a", encoding="utf-8") as file:
                file.write(date.strftime("%Y/%m/%d") + "\n") 
                file.write("薬：" + str(record.medicine) + "\n")
                file.write("時間帯：" + str(record.time) + "\n")
                file.write("服薬状態：" + str(record.status) + "\n")
                file.write("メモ：" + memo + "\n") 
                file.write("--------------------\n")
        elif memo_choice=="2":
            memo=("")
        else:
            print("正しい番号を入力してください")
            

    # 服薬記録を見る
    elif choice == "2":
        print("服薬記録を表示します")

        year = input("年を入力してください：")
        month = input("月を入力してください：")
        day = input("日を入力してください：")

        try:
            date = datetime(int(year), int(month), int(day)) # 入力した年・月・日を日付にする
        except ValueError:
            print("正しい日付を入力してください")
            continue


        for record in records: # 服薬記録を1件ずつ取り出す
            if record.date == date: # 入力した日付と同じか確認
                print(record.date.strftime("%Y/%m/%d"), 
                    record.medicine, 
                    record.time, 
                    record.status
                    )
                

    # 薬を管理する
    elif choice == "3":
        print("薬を管理します")

        while True:
            print("1. 薬を確認する")
            print("2. 薬を追加する")
            print("3.薬を削除する")
            print("4.服薬記録を削除する")
            print("5. メニューに戻る")

            medicine_choice = input("番号を入力してください：")

            if medicine_choice == "1":
                for medicine in medicines: # 薬のリストから1つずつ取り出す
                    print(medicine.name)

            elif medicine_choice == "2":
                medicine = input("薬の名前を入力してください：")

                already_registered = False # 薬が登録済みか確認するための変数

                for m in medicines:
                    if m.name == medicine: # 登録済みの薬と入力した薬の名前を比較
                        already_registered = True

                # すでに登録されているか確認
                if already_registered:
                    print("既に登録されています")
                else:
                    medicine = Medicine(medicine) # 入力した薬の名前をMedicineを作る
                    medicines.append(medicine) # 薬をリストに追加する
                    db.save_medicine(medicine) # 薬をデータベースに保存する
            
            elif medicine_choice == "3":
                for i, medicine in enumerate(medicines, start=1):
                                print(i, medicine)
                try:
                    delete_choice = input("削除する薬の番号を入力してください：")
                    medicine = medicines[int(delete_choice) - 1]
                except (ValueError, IndexError):
                    print("正しい番号を入力してください")
                    continue
                
                medicines.remove(medicine)
                db.delete_medicine(medicine)

            elif medicine_choice == "4":
                print("服薬記録を削除します")
                
                for i, record in enumerate(records, start=1):
                    print(i, record.date.strftime("%Y/%m/%d"),
                          record.medicine,
                          record.time,
                          record.status)

                try:
                    delete_choice = input("削除する記録の番号を入力してください：")
                    record = records[int(delete_choice) - 1]
                except (ValueError, IndexError):
                    print("正しい番号を入力してください")
                    continue
                
                db.delete_record(record.id)
                records.remove(record)


            elif medicine_choice == "5":
                break #薬の管理のループを終了する

            else:
                print("正しい番号を入力してください")

    # CSVに出力する
    elif choice == "4":
        print("CSVファイルに出力します")
        exporter = CSVExporter() # CSVに出力するための準備
        exporter.export(records) #recordsをCSVに出力

    # アプリを終了する
    elif choice == "5":
        print("アプリを終了します")

        break

    else:
        print("正しい番号を入力してください")