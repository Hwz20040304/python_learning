# #一个关于布尔值的练习题
# user_input = input("请输入一个数字 ：") #input的输入是一个字符串类型 我们需要将其转换为正整数
# user_input = int(user_input)  #将字符串转换为整数类型
# if user_input > 10:
#     print("输入的数字大于10")
# else:
#     print("输入的数字小于或等于10") 
# #关于条件语句和循环
# age = 20
# if age >= 18:
#     print("你是成年人")
# elif age<30:
#     print("你是青年人") #elif是 else if的缩写 如果前面的条件不成立 则判断elif后的条件
# else:
#     print("你是未成年人")  #else表示前面的条件都不成立时执行的代码块
# #关于循环语句
# #首先是for循环
# 
# count = 0
# while count < 3:
#     print("循环次数:", count)
#     count += 1  #count = count + 1
# #关于循环的练习题
# user_input = int(input("请输入一个正整数："))
# if user_input < 0:
#     print("输入的数字是负数")
# elif user_input == 0:
#     print("输入的数字是零")
# elif 1 < user_input < 10:
#     print("输入的数字在1到10之间")
# else:
#     print("输入的数字大于等于10")   
#list 和循环
#列表是常用的数据结构之一，可以存储多个元素。可以通过索引来访问和修改列表中的元素
#定义和创建列表 列表是一个有序的集合 可以包含不同类型的元素[]来创建一个列表
# my_list = [1,2,3,4,5]
# #访问列表元素 通过索引来访问列表中的元素 索引从0开始
# first_element = my_list[0]  #访问第一个元素
# print("第一个元素是:", first_element)
# #修改列表元素 通过索引来修改列表中的元素
# my_list[1] = 20  #将第二个元素修改为20
# print("修改后的列表是:", my_list)
# #列表操作
# #添加元素 使用append()方法在列表末尾添加元素
# my_list.append(6)
# print("添加元素后的列表是:", my_list)
# #删除元素 使用remove()方法删除指定元素
# my_list.remove(3)
# print("删除元素后的列表是:", my_list)
# #获取列表长度
# print("链表的长度为", len(my_list))
# #遍历列表 使用for循环遍历列表中的元素
# print("遍历列表中的元素:")
# for element in my_list:
#     print(element)
# #列表的嵌套
# nested_list = [[1,2,3], [4,5,6]]
# print("第一个子列表的第二个元素是:", nested_list[0][1])  
#列表练习题
#处理学生的成绩 有一个包含多个学生成绩的列表编写一个程序，遍历这个列表，输出每个学生的成绩，并计算所有学生的平均成绩。
# grades = [85,92,78,90,88]
# print("学生的成绩如下:")
# total = 0
# for grade in grades:
#     print(grade)
#     total += grade  #计算总成绩
# average = total / len(grades)  #计算平均成绩 这里的len是用len函数计算学生的数量用来做除法
# print("所有学生的平均成绩是:", average) 

