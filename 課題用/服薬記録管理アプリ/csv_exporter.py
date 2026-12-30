from abc import ABC, abstractmethod
import csv
# データを出力するクラスの基本となる親クラス
class DataExporter(ABC):

    # 子クラスのexportメソッド
    @abstractmethod
    def export(self, records):
        pass
    

# 服薬記録をCSV形式に出力するクラス
class CSVExporter(DataExporter):
    
    # 服薬記録をCSVファイルに書き込む
    def export(self, records):
        with open("records.csv", "w", newline="", encoding="utf-8-sig") as file: # CSVファイルを作成して開く
            writer = csv.writer(file) # CSVに書き込む準備
            writer.writerow(["日付", "薬", "時間帯", "状態"]) # CSVに項目名を書き込む
            
            for record in records: #服薬記録を1件ずつ取り出す
                writer.writerow([
                                record.date.strftime("%Y/%m/%d"),
                                record.medicine,
                                record.time,
                                record.status
                                ]) ## 服薬記録をCSVに出力する
                
