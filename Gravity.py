M_one = 4000 
#("what is the mass of the rocket")

M_two = 5.972e24 
#("What is the mass of the planet")

gravity_const= 6.6743e-11   

radius= 6371000 

#test
Total_time=0
dt=0.01



i=1
gravity=gravity_const*M_two/(radius**2)
velocity=10000
hight=0
d=0

while True:
    x= velocity*dt -.5 *(dt**2)*gravity
    if velocity>0:
        peak=hight
    hight=x+hight
    velocity=velocity-dt*gravity
    gravity=gravity_const*M_two/((hight+radius)**2)
    Total_time=dt+Total_time
    d= (x**2+0)**.5+d


  
  
    if hight<=0:
        break
print(f"{peak}m  {Total_time}s flight distance {d}")



