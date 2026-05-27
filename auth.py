def authenticate_user(username: str, password: str) -> bool:
    """
    用户登录认证
    :param username: 用户名
    :param password: 密码
    :return: 认证成功返回True，失败返回False
    """
    if username == "admin" and password == "123456":
        return True
    return False
