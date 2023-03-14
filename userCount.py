class UserCount(object):
 def __init__(self):
   self.count = 1
   
 def getCount(self):
    return self.count
   
 def increaseCount(self):
    self.count += 1

userCounter = UserCount()
