from tkinter import *

##delt = 0 #Змінна, відповідаюча за колір
##steps = 0 #Змінна, відповідаюча за кроки (малювання ліній)

class Number:
    def __init__(self, num):
        self.num = num
        self.delt = 0
        self.steps = 0

    def count(self):
        pass

    #Функція для малювання лінії
    def draw(self, step, delt):
        cnvs.create_line([self.num,0], [self.num, step], \
                         fill = "#" + \
                         hex(delt // 65)[2:].zfill(3))    
    

#Функція для визначення відтінка кольору та довжини діаграми
def function(x):
##    global delt, steps
    n.steps += 1 #steps = steps + 1
    n.delt = max(n.delt, x)
##    print(steps, delt)

    if x - 1 > 0.5:
        if x % 2 == 0:
            x = x // 2
        else:
            x = x * 3 + 1
        function(x)
        
#Функція для малювання лінії
##def draw(num, step, delt):
##    cnvs.create_line([num,0], [num, step], \
##                     fill = "#" + \
##                     hex(delt // 65)[2:].zfill(3))
    
tk = Tk()

cnvs = Canvas(tk, width = 500, height = 500, \
              bg = "#C1F7F7")
cnvs.pack()

step_count = []
delta_count = []

#Цикл для малювання діаграми за кількістю кроків
for i in range(1000):
    n = Number(i)
    function(i)

##    step_count.append(steps)
##    print(step_count)
##    delta_count.append(delt - i)
##    print(delta_count)
    
    n.draw(n.steps, n.delt)
    n.delt = 0
    n.steps = 0
    tk.update()


tk.mainloop()


