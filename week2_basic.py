import json
from pathlib import Path
import re

p = Path("course_info.json")

course_info = [
    # 周一（单周）
    {"name": "高级程序设计", "week": "单周", "day": "周一", "start": "8:00", "end": "9:40", "room": "B座105"},
    {"name": "高等数学A（一）", "week": "单周", "day": "周一", "start": "10:00", "end": "11:40", "room": "C座403"},
    {"name": "军事理论", "week": "单周", "day": "周一", "start": "14:00", "end": "15:40", "room": "D座206"},
    {"name": "习近平新时代中国特色社会主义思想概论", "week": "单周", "day": "周一", "start": "16:00", "end": "17:40", "room": "A座311"},
    {"name": "新生课", "week": "单周", "day": "周一", "start": "19:00", "end": "20:40", "room": "B座113"},

    # 周一（双周）
    {"name": "高级程序设计", "week": "双周", "day": "周一", "start": "8:00", "end": "9:40", "room": "B座105"},
    {"name": "高等数学A（一）", "week": "双周", "day": "周一", "start": "10:00", "end": "11:40", "room": "C座403"},
    {"name": "军事理论", "week": "双周", "day": "周一", "start": "14:00", "end": "15:40", "room": "D座206"},
    {"name": "习近平新时代中国特色社会主义思想概论", "week": "双周", "day": "周一", "start": "16:00", "end": "17:40", "room": "A座311"},
    {"name": "新生课", "week": "双周", "day": "周一", "start": "19:00", "end": "20:40", "room": "B座113"},

    # 周二
    {"name": "数据结构", "week": "单周", "day": "周二", "start": "8:00", "end": "9:40", "room": "B座307"},
    {"name": "数据结构", "week": "双周", "day": "周二", "start": "8:00", "end": "9:40", "room": "B座307"},
    {"name": "高等数学A（一）", "week": "双周", "day": "周二", "start": "10:00", "end": "11:40", "room": "C座105"},

    # 周三
    {"name": "大学英语（一）", "week": "单周", "day": "周三", "start": "8:00", "end": "9:40", "room": "外语网络楼353"},
    {"name": "大学英语（一）", "week": "双周", "day": "周三", "start": "8:00", "end": "9:40", "room": "外语网络楼353"},

    # 周四
    {"name": "体育", "week": "单周", "day": "周四", "start": "10:00", "end": "11:40", "room": "待定"},
    {"name": "高等数学A（一）", "week": "单周", "day": "周四", "start": "14:00", "end": "15:40", "room": "B座102"},
    {"name": "习近平新时代中国特色社会主义思想概论", "week": "双周", "day": "周四", "start": "8:00", "end": "9:40", "room": "C座507"},
    {"name": "体育", "week": "双周", "day": "周四", "start": "10:00", "end": "11:40", "room": "待定"},
    {"name": "高等数学A（一）", "week": "双周", "day": "周四", "start": "14:00", "end": "15:40", "room": "B座102"},

    # 周五（单周）
    {"name": "数据结构", "week": "单周", "day": "周五", "start": "8:00", "end": "9:40", "room": "B座106"},
    {"name": "大学生心理健康教育（一）", "week": "单周", "day": "周五", "start": "14:00", "end": "15:40", "room": "B座214"},
    {"name": "高级程序设计", "week": "单周", "day": "周五", "start": "16:00", "end": "17:40", "room": "B座105"},

    # 周五（双周）
    {"name": "数据结构", "week": "双周", "day": "周五", "start": "8:00", "end": "9:40", "room": "B座106"},
    {"name": "科学思维与论文写作", "week": "双周", "day": "周五", "start": "14:00", "end": "15:40", "room": "B座414"},
    {"name": "高级程序设计", "week": "双周", "day": "周五", "start": "16:00", "end": "17:40", "room": "B座105"}
]

if not(p.exists()):
    course_js = json.dumps(course_info)
    p.write_text(course_js,encoding="utf-8")

def menu():
    print("------------------------")
    print("1.查看课程(仅支持星期)")
    print("2.添加课程")
    print("3.查找课程")
    print("4.退出")
    print("------------------------")

def change1(str):
    res1 = re.search(r"(\d+)[:：](\d+)",str)
    return int(res1.group(1))        #提取时间的小时部分

def CheckCourses():
    day = input("要查询哪天的课程(单/双周，周几):")
    res = re.search(r"([单双])周，周([一二三四五六日])",day)
    if not res:
        print("输入格式错误，按照示例输入")
        return  #修改二
    week = res.group(1)
    date = res.group(2)

    try:
        courses_js = p.read_text(encoding="utf-8")
        courses_info = json.loads(courses_js)
    except json.JSONDecodeError:
        print("课程文件损坏，请检查")
        return

    course_li = []
    for row in courses_info:
        if row["week"][0] == week:
            if row["day"][1] == date:
                course_li.append(row)

    for row in sorted(course_li,key=lambda x:change1(x["start"])):    #提取开始时间的小时部分排序
        print(f"{row["name"]}  {row["start"]}-{row["end"]}  {row["room"]}")
        print("")

def add_course():
    def input_not_empty(str):
        while True:
            value = input(str).strip()
            if value:
                return value
            print("输入不能为空请重新输入")

    print("请输入要添加的课程信息")
    name = input_not_empty("课程名字:")
    week = input_not_empty("单周/双周:")
    day = input_not_empty("日期(例:周一):")
    start = input_not_empty("上课时间(例:8:00):")
    end = input_not_empty("下课时间(例:9:40):")
    room = input_not_empty("教室(例:A座101):")

    courses_info = json.loads(p.read_text("utf-8"))
    courses_info.append({"name":name,"week":week,"day":day,"start":start,"end":end,"room":room})
    p.write_text(json.dumps(courses_info),encoding="utf-8")  #修改一，添加时要二次读取

def search():
    try:
        courses_js = p.read_text(encoding="utf-8")
        courses_info = json.loads(courses_js)
    except json.JSONDecodeError:
        print("课程文件损坏，请检查")
        return

    course = input("请输入要查询的课程:")

    print("该课程的课程信息如下")
    print("单周:")

    course_li = []
    for row in courses_info:
        if course in row["name"] and row["week"] == "单周":  #关键词匹配，降低课程名字的严格性
            course_li.append(row)

    def change2(row):
        if row["day"] == "周一":
            return (1,change1(row["start"]))
        if row["day"] == "周二":
            return (2,change1(row["start"]))
        if row["day"] == "周三":
            return (3,change1(row["start"]))
        if row["day"] == "周四":
            return (4,change1(row["start"]))
        if row["day"] == "周五":
            return (5,change1(row["start"]))
        if row["day"] == "周六":
            return (6,change1(row["start"]))
        if row["day"] == "周七":
            return (7,change1(row["start"]))

    for row in sorted(course_li,key=lambda x:change2(x)):
        print(f"{row["day"]}  {row["start"]}-{row["end"]}  {row["room"]}")
        print("")

    print("双周:")
    
    course_li = []
    for row in courses_info:
        if course in row["name"] and row["week"] == "双周":
            course_li.append(row)

    for row in sorted(course_li,key=lambda x:change2(x)):
        print(f"{row["day"]}  {row["start"]}-{row["end"]}  {row["room"]}")
        print("")




while True:
    menu()

    try:
        ip = int(input("请输入序号:"))
        if ip == 1:
            CheckCourses()
        elif ip == 2:
            add_course()
        elif ip == 3:
            search()
        elif ip == 4:
            print("退出")
            break
        else:
            print("请输入正确序号")
    except:
        print("请输入正确序号")

        
    
        
            
            
