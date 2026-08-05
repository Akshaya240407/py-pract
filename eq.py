class student:
    def __init__(self,name):
        self.name=name
    def __eq__(self,other):
        return self.name==other.name
s1=student("rahul")
s2=student("rahul")
s3=student("rohit")
print(s1==s2)
print(s1==s3)