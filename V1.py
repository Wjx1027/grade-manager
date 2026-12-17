def score_total(scores : dict) -> float:
    total = sum(scores.values())
    return total


def find_student(students : dict, sid : str) -> dict | None:
    return students.get(sid)

  
def add_student(students: dict, sid: str, name: str, scores: dict) -> bool:
    if find_student(students, sid) is None:
        students[sid] = {"name": name, "scores": scores}
        return True
    return False


def delete_student(students: dict) -> None:
    sid = input("请输入要删除的学生的学号：").strip()
    student = find_student(students, sid)
    if student is None:
        print("没有这个学号的学生")
        return 
    del students[sid]
    print(f"已删除 {student['name']}")


def show_one(students: dict) -> None:
    sid = input("请输入要查询的学生的学号：").strip()
    student = find_student(students, sid)
    if student is None:
        print("没有这个学号的学生")
        return 
    score = student['scores']
    total = score_total(score)
    print(f"{sid} {student['name']} 总分 {total:.1f} 平均 {total/len(score):.1f}")


def update_score(students: dict) -> None:
    sid = input("请输入想要修改成绩的学生的学号：").strip()
    student = find_student(students, sid)
    if student is None:
        print("没有这个学号的学生")
        return 
    subject = input("请输入要修改的成绩的科目：").strip()
    if subject not in student['scores']:
        print("无效科目，请重新输入")
        return 
    score = float(input(f"请输入{subject}成绩：").strip())
    student['scores'][subject] = score
    print("已修改")
 


def show_stats(students: dict) -> None:
    if not students:
        print("还没有学生")
        return
    
    print(f"人数 {len(students)}")
    totals = 0
    max_total = 0
    min_total = float('inf')
    max_sid = ""
    min_sid = ""
    for sid, info in students.items():
        total = score_total(info['scores'])
        totals += total
        if total > max_total:
            max_total = total
            max_sid = sid
        if total < min_total:
            min_total = total
            min_sid = sid
    avg = totals / len(students)
    print(f"总成绩 {totals:.1f} 平均成绩 {avg:.1f}")
    print(f"最高成绩 {max_total:.1f} 姓名 {students[max_sid]['name']}")
    print(f"最低成绩 {min_total:.1f} 姓名 {students[min_sid]['name']}")
    print("不及格学生：")
    fail_names = []
    for sid, info in students.items():
        for score in info['scores'].values():
            if score < 60:
                fail_names.append(info['name'])
                break
    print(fail_names)
    



def main(students: dict):
    while True:
        print("1.添加  2.删除 3.修改  4.查询  5.全部  6.统计  0.退出")
        choice = input("请输入您的选择：").strip()
        if choice == "1":
            sid = input("请输入学号：").strip()
            name = input("请输入姓名：").strip()
            scores = {}
            for subject in ["语文", "数学"]:
                scores[subject] = float(input(f"请输入{subject}成绩：").strip())
            if add_student(students, sid, name, scores):
                print("添加成功")
            else:
                print("添加失败")
        elif choice == "2":
            delete_student(students)
        elif choice == "3":
            update_score(students)
        elif choice == "4":
            show_one(students)
        elif choice == "5":
            print("所有学生信息：")
            for sid, info in students.items():
                print(f"{sid} {info['name']} 总分 {score_total(info['scores']):.1f}")
        elif choice == "6":
            show_stats(students)
        elif choice == "0":
            break
        else:
            print("无效选择，请重新输入")


if __name__ == "__main__":
    students = {
    "1001": {"name": "张三", "scores": {"语文": 90, "数学": 85}},
    "1002": {"name": "李四", "scores": {"语文": 58, "数学": 92}},
    "1003": {"name": "王五", "scores": {"语文": 77}},
    }
    main(students)