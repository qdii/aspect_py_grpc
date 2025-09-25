import mm.user_pb2 as user_pb2


def __init__(self) -> None:
    user = user_pb2.User(name="foo")
    print(user.name)
