
def validate_age(age_input):
    """验证年龄输入的有效性"""
    try:
        age = int(age_input)  
    except ValueError:
        return "输入错误"       

    if age < 0:
        return "输入错误"       
    elif age < 18:
        return "年龄无效"       
    elif age > 60:
        return "年龄无效"       
    else:
        return "年龄有效"       
