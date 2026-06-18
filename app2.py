from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

#create database
engine = create_engine('sqlite:///User_post_Info.db', echo=False)
engine.connect()

#create table based on model
Base = declarative_base()

class User(Base):
    __tablename__= "users"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String)
    age = Column(Integer)

    posts = relationship('Post', back_populates='user')


class Post(Base):
    __tablename__= "posts"
    id = Column(Integer, primary_key=True)
    title = Column(String)
    user_id = Column(Integer, ForeignKey('users.id'))

    user = relationship('User', back_populates='posts')    

Base.metadata.create_all(engine)

session = sessionmaker(bind=engine)
sessionlocal = session()

#user1 = User(name='mehdi', email='mehdi@yaho.com', age=25)
#user2 = User(name='reza', email='reza@yaho.com', age=22)

#sessionlocal.add_all([user1, user2])
#sessionlocal.commit()

#post1 = Post(title='tetle1', user_id=1)
#post2 = Post(title='tetle2', user_id=1)
#sessionlocal.add_all([post1, post2])
#sessionlocal.commit()

user = sessionlocal.query(User).filter_by(id=1).first()
print(user.posts)
for post in user.posts:
    print(post.title)
    print(post.id)
    print('-'*30)


post = sessionlocal.query(Post).filter_by(id=1).first()
print(post.user.name)
print(post.user.age)