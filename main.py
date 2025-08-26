s1 = {"a",'b','c','d','e'}
s2= {'b','d','v','x','y','z'}

union = s1.union(s2)
print(union)

intersection = s1.intersection(s2)
print(intersection)


die = [1,2,3,4,5,6]

A = {x for x in die if x % 2 != 0}
B = {x for x in die if x > 2 }

p_a = len(A)/ len(die)
p_b = len (B)/ len(die)
p_a_and_p_b = len(A & B )/ len(die)
p_a_or_p_b =  p_a + p_b - p_a_and_p_b 
print(p_a_or_p_b)