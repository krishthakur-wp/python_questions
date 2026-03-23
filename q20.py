class User:
    def __init__(self, name):
        self.name = name

class Post:
    def __init__(self, content):
        self.content = content

class Comment:
    def __init__(self, text):
        self.text = text
obj = User("Alice")
print(obj.name)
post = Post("Hello, world!")
print(post.content)
comment = Comment("Nice post!")
print(comment.text)