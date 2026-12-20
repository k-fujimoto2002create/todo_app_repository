import datetime as dt

categorylist = ["仕事", "勉強", "生活", "その他"]
prioritylist = ["低", "中", "高"]

def add() :
    newtask = input("新しいタスクを入力してください：")
    while True :
        priority = input("優先度を入力してください（低・中・高）：")
        if priority in prioritylist :
            break
        else :
            print("低・中・高の中から選んでください")
            continue
    while True :
        category = input("カテゴリーを入力してください（仕事・勉強・生活・その他）：")
        if category in categorylist :
            break
        else :
            print("仕事・勉強・生活・その他の中から選んでください")
            continue
    while True :
        date_string = input("期限を設定してください（yyyymmdd または 期限なし）：")
        if date_string == "期限なし" :
            date = date_string
            break
        else :
            try :
                date = dt.date.fromisoformat(date_string)
                break
            except ValueError:
                print("正しい値を入力してください")
                continue

    newdict = {"task":newtask, "priority":priority, "category":category, "deadline":date, "comp":False}
    return newdict

def display(datalist) :
    if datalist :
        print("--- タスク一覧 ---")
        for i, data in enumerate(datalist, 1) :
            if data["comp"] :
                print(f"★ {i}. {data["task"]} [{data["priority"]}] [{data["category"]}] {data["deadline"]}")
            else :
                print(f"{i}. {data["task"]} [{data["priority"]}] [{data["category"]}] {data["deadline"]}")
    else :
        print("データがありません。先にデータを読み込むか、新たに作成してください")

def complete(datalist) :
    while True :
        display(datalist)
        value = input("完了したタスクを番号で選択してください（qで終了）：")
        if value == "q" :
            break
        try :
            num = int(value)
            if num > len(datalist) :
                print("正しい番号を入力してください")
            else :
                index = num - 1
                data = datalist[index]
                data["comp"] = True
        except ValueError :
            print("半角数字で入力してください")

def delete(datalist) :
    while True :
        display(datalist)
        value = input("消去するタスクを選んでください（すべて消去する[all]、終了する[q]）：")
        if value == "all" :
            INDEX = 0
            num = 1
            length = len(datalist)
            while num <= length :
                del datalist[INDEX]
                num += 1
            break
        elif value == "q" :
            break
        else :
            try :
                num = int(value)
                if num > len(datalist) :
                    print("正しい番号を入力してください")
                else :
                    index = num - 1
                    del datalist[index]
            except ValueError :
                print("半角数字で入力してください")

def save(datalist) :
    file = "todo_list.txt"
    with open(file, "wt", encoding="utf-8") as fileobj :
        for data in datalist :
            fileobj.write(f"{data["task"]},{data["priority"]},{data["category"]},{data["deadline"]},{int(data["comp"])}\n")

def load(datalist) :
    file = "todo_list.txt"
    with open(file, "rt", encoding="utf-8") as fileobj :
        while True :
            line = fileobj.readline()
            aline = line.rstrip()
            if aline :
                data = aline.split(",")
                task = data[0]
                priority = data[1]
                category = data[2]
                deadline = data[3]
                comp = bool(int(data[4]))
                datadict = {"task":task, "priority":priority, "category":category, "deadline":deadline, "comp":comp}
                datalist.append(datadict)
            else :
                break                

def terminate() :
    print("終了しました。")

def edit(datalist) :
    while True :
        display(datalist)
        num = input("編集するタスク番号：")
        try:
            index = int(num) - 1
            if index <= len(datalist) - 1 :
                data = datalist[index]
                comp = data["comp"]
                print("--- タスク編集 ---")
                print(f"現在のタスク名：{data["task"]}")
                newtask = input("新しいタスク名：")
                while True :
                    print(f"現在の優先度:{data["priority"]}")
                    priority = input("新しい優先度（低・中・高）：")
                    if priority in prioritylist :
                        break
                    else :
                        print("低・中・高の中から選んでください")
                        continue
                while True :
                    print(f"現在のカテゴリー：{data["category"]}")
                    category = input("新しいカテゴリー（仕事・勉強・生活・その他）：")
                    if category in categorylist :
                        break
                    else :
                        print("仕事・勉強・生活・その他の中から選んでください")
                        continue
                while True :
                    print(f"現在の期限：{data["deadline"]}")
                    date_string = input("新しい期限（yyyymmdd または 期限なし）：")
                    if date_string == "期限なし" :
                       deadline = date_string
                       break
                    else :
                        try :
                            deadline = dt.date.fromisoformat(date_string)
                            break
                        except ValueError:
                            print("正しい値を入力してください")
                            continue
            else :
                print("正しい番号を入力してください")
                continue
            newdict = {"task":newtask, "priority":priority, "category":category, "deadline":deadline, "comp":comp}
            datalist[index] = newdict
            print("タスクを更新しました")
            break
        except ValueError :
            print("半角数字で入力してください")
            continue