def check_number(num):
    coverage_log = []  # 插桩：初始化一个日志列表
    if num > 0:
        coverage_log.append("Entered True Branch")  # 插桩：记录进入真分支
        result = "Positive"
    else:
        coverage_log.append("Entered False Branch") # 插桩：记录进入假分支
        result = "Non-Positive"
    print(coverage_log)  # 插桩：打印出覆盖情况
    return result

print(check_number(2))