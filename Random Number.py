import random
print(random.randrange(10))
print(random.randrange(10,20))
print(random.randrange(100,200,2))
print(random.randrange(100,200))
print(random.random())
print(random.uniform(0.5,1.5))
print(random.choice("tutorialspoint"))
print(random.choice(range(15)))
print(random.choice([1,5,31,6,29,55,5]))
print(random.choice((15,31,6,29,25,55)))

name="luiypeducation"
print(random.choices(name,k=2))
num=[10,20,30,40,50]
(random.shuffle(num))
print(num)

name="luiype ducation"
nm=random.sample(name,k=2)
print(name,nm)

name="luiyp class"
nm=random.sample(name,k=2)
print(name,nm)