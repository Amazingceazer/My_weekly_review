noise_makers = [ ]
print(noise_makers, len(noise_makers))
noise_makers.append("Dorcas")
print(noise_makers, len(noise_makers))
noise_makers.append("Bethel")
print(noise_makers, len(noise_makers))

colors = ["blue","black","black","white","red","yellow","green"]
#print(colors, len(colors))
#colors.pop()
#print(colors, len(colors))
#colors.insert(1,"orange")
#print(colors)
#colors.remove("black")
#print(colors)
colors.insert(20, "violet")
print(colors)

fruits = ["orange","mango","apple","pear"]
fruits[0]
fruits[-1]
print(fruits[0], fruits[-1])
fruits[1] = "grapes"
print(fruits)
fruits[0],fruits[-1] = fruits[-1], fruits[0]
print(fruits)

#fruits[0],fruits[-2]= "pears","orange"
#print(fruits)
print(fruits[0:3])
print(fruits)

a = [1,2,3,[4,5,[6,7[8],9]]]
a[0][1][2][3]
a[]
