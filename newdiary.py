import datetime
while True:
    print("My Diary")
    print("write diary")
    print("read diary")
    print("search word")
    print("exit")
    choice = input("enter choice")
    if choice == "write diary":
        date = datetime.date.today()
        diary = input("write your diary")
        f = open("diary.txt", "a")
        f.write(str(date))
        f.write("\n")
        f.write(diary)
        f.write("\n")
        f.close()
        print("diary saved")
    elif choice == "read diary":
        f = open("diary.txt", "r")
        print(f.read())
        f.close()
    elif choice == "search word":
        word = input("enter word")
        f = open("diary.txt", "r")
        data = f.read()
        if word in data:
            print("word found")
        else:
            print("word not found")
            f.close()
    elif choice == "exit":
        print("exit")