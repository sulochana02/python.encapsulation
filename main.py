from user import User   # type: ignore # import class

u = User()
u.set_user("john", "1234")

u.register()
u.login()