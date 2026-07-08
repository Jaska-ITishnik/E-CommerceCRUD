from model import db, User


def start():
    db.create_all()


start()

user1 = User.create(
    first_name="Alijon",
    last_name="Valiyev",
    gender="male",
    phone="975761604",
    email='alijon@gmail.com',
    dob="16-12-2004"
)
