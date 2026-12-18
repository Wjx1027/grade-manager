import json

class Student:
    def __init__(self, name, scores):
        self.name = name
        self.scores = scores
    
    def total(self):
        return sum(self.scores.values())
    
    def average(self):
        return self.total() / len(self.scores)


class StudentManager:
    def __init__(self):
        self.students = {}
    
    def add(self, sid, name, scores):
        if sid in self.students:
            return False
        self.students[sid] = {"name": name, "scores": scores}
        return True
    
    def delete(self, sid):
        if sid not in self.students:
            return False
        del self.students[sid]
        return True
    
    def update(self, sid, subject, score):
        if sid not in self.students:
            return False
        if subject not in self.students[sid]["scores"]:
            return False
        self.students[sid]["scores"][subject] = score
        return True
    
    def get(self, sid):
        return self.students.get(sid, None)
    
    def list_all(self):
        results = []
        if not self.students:
            return results
        for sid, info in self.students.items():
            s = Student(info["name"], info["scores"])
            results.append(f"{sid} {s.name} 总分 {s.total():.1f} 平均 {s.average():.1f}")
        return results
    
    def stats(self):
        results = {}
        if not self.students:
            return results
        totals = 0
        count = 0
        min_total = float('inf')
        max_total = 0
        max_sid = ""
        min_sid = ""
        fail_name = []
        for sid, info in self.students.items():
            s = Student(info["name"], info["scores"])
            total = s.total()
            totals += total
            if total > max_total:
                max_total = total
                max_sid = sid
            if total < min_total:
                min_total = total
                min_sid = sid
            for subject, score in info["scores"].items():
                if score < 60:
                    fail_name.append(info["name"])
                    break
            count += 1
        results["人数"] = count
        results["总成绩"] = totals
        results["平均成绩"] = totals / count
        results["最高成绩"] = self.students[max_sid]["name"]
        results["最低成绩"] = self.students[min_sid]["name"]
        results["不及格姓名"] = fail_name
        return results
    
    def load(self,path="students.json"):
        try:
            with open(path, "r", encoding="utf-8")as f:
                self.students = json.load(f)
        except FileNotFoundError:
            self.students = {}
        except json.JSONDecodeError:
            self.students = {}
        return self.students
    
    def save(self, path="students.json"):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.students, f, ensure_ascii=False, indent=2)
    
def main(manager):
    while True:
        print("1.添加  2.删除 3.修改  4.查询  5.全部  6.统计  0.退出")
        choice = input("请输入您的选择：").strip()
        if choice == "1":
            sid = input("请输入学号：").strip()
            name = input("请输入姓名：").strip()
            scores = {}
            for subject in ["语文", "数学", "英语"]:
                scores[subject] = float(input(f"请输入{subject}成绩：").strip())
            if manager.add(sid, name, scores):
                print("添加成功")
            else:
                print("添加失败")
        elif choice == "2":
            sid = input("请输入要删除的学生的学号：").strip()
            if manager.delete(sid):
                print("已删除")
            else:
                print("没有这个学号的学生")
        elif choice == "3":
            sid = input("请输入想要修改成绩的学生的学号：").strip()
            info = manager.get(sid)
            if info is None:
                print("没有这个学号的学生")
                continue
            subject = input("请输入要修改的成绩的科目：").strip()
            if subject not in info["scores"]:
                print("无效科目，请重新输入")
                continue
            score = float(input(f"请输入{subject}成绩：").strip())
            if manager.update(sid, subject, score):
                print("已修改")
            else:
                print("修改失败")
        elif choice == "4":
            sid = input("请输入要查询的学生的学号：").strip()
            info = manager.get(sid)
            if info is None:
                print("没有这个学号的学生")
                continue
            s = Student(info["name"], info["scores"])
            print(f"{sid} {s.name} 总分 {s.total():.1f} 平均 {s.average():.1f}")
        elif choice == "5":
            if not manager.list_all():
                print("还没有学生")
                continue
            rows = manager.list_all()
            for row in rows:
                print(row)
        elif choice == "6":
            if not manager.list_all():
                print("还没有学生")
                continue
            st = manager.stats()
            for k, v in st.items():
                print(f"{k} : {v}")
        elif choice == "0":
            break
        else:
            print("无效选择，请重新输入")

if __name__ == "__main__":
    manager = StudentManager()
    manager.load()
    main(manager)
    manager.save()