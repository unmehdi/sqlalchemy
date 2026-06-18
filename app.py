from sqlalchemy import create_engine , Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker

#create database
engine = create_engine('sqlite:///Info.db' , echo=False)
engine.connect()

#create table based on model
Base = declarative_base()

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String)
    age = Column(Integer)

class Student(Base):
     
    __tablename__ = 'students'

    stid = Column(Integer, primary_key=True)
    stname = Column(String)
    national_code = Column(String)
    gpa = Column(Float)

Base.metadata.create_all(engine)

#create session
Session = sessionmaker(bind=engine)
sessionloacl = Session()

#create user
# user1 = User(name='Ali', email='ali@yahoo.com', age=20)
# user2 = User(name='ahmad', email='ahmad@yahoo.com', age=36)

# sessionloacl.add(user1)
# sessionloacl.add(user2)
# sessionloacl.commit()

# select all user

# user_lists = sessionloacl.query(User).all()
# print(user_lists)
# for user in user_lists:
#     print(f'name: {user.name}')
#     print(f'name: {user.email}')
#     print(f'name: {user.age}')
#     print('-'*30)

# select by name

# user = sessionloacl.query(User).filter_by(age=20).first()
# print(user.name)
# print(user.age)

# result = sessionloacl.query(User).filter(User.name.like('%A%')).all()
# print(result)

# user_delete = sessionloacl.query(User).filter_by(age=20).first()
# sessionloacl.delete(user_delete)
# sessionloacl.commit()

# user_update = sessionloacl.query(User).filter_by(name ='ahmad').first()
# user_update.age = 45
# user_update.email  = 'ahmad123@gmail.com'
# sessionloacl.commit()