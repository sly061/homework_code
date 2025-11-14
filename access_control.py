def grant_access(is_employee, has_high_clearance, is_within_visit_window, is_escorted):
    #决定是否授予门禁访问权限。参数:
    #is_employee (bool): 是否是内部员工
    #has_high_clearance (bool): 是否拥有高级别安全许可
    #is_within_visit_window (bool): 是否在访问时间窗口内
    #is_escorted (bool): 是否有内部员工陪同
    #返回:
    bool: True #授予访问权限， False 拒绝访问权限
    grant = False
    # 主要授权逻辑：一个复杂的条件判断
    if is_employee and (has_high_clearance or (is_within_visit_window and is_escorted)):
        grant = True
    return grant

print(grant_access(False, False, False, False))
