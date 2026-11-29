import numpy as NP
from Error import Error_Test
#fPrompt=["\nEnter the angle in degrees: ",
    #"\nEnter the latitude in degrees: ",
    #"\nEnter longitude in degrees: "
    #"\nEnter the initial at the very start velocity in m/s: ",
    #"\nEnter the mass of the planet in kg: ",
    #"\nEnter the width onxsndfdssnf the planet in km: ",
   # "\nEnter the mass of the object in kg:",
  #  "\nEnter the time of acceleration in seconds (enter 0 if there is no acceleration): ",
 #   "\nEnter the acceleration of the rocket in m/s^2: ",]
 # Will add and fix gravity and acceleration later#

def Data_Input(n):
    Prompt=["\nEnter the angle in degrees: ",
    "\nEnter the initial at the very start velocity in m/s: ",
    "\nEnter the gravity in m/s^2: ",
    "\nEnter the time of acceleration in seconds (enter 0 if there is no acceleration): ",
    "\nEnter the acceleration of the rocket in m/s^2: ",]
    M_Data=[None]*len(Prompt)

    if n==0:
        M_Data=[input(i) for i in Prompt]
    elif 1<=n<=5:
        M_Data[n-1]= input(Prompt[n-1])

    return M_Data

#Starts here.
Data= Data_Input(0)
New_Data=[None]*len(Data)
print(Data)


        #Error_Test(Type,Func_input, Lrange,Urange)is imported from Error.py to prevent the user from entering invalid inputs.
        # The function will return a value of 0 if the input is invalid, NOT return a ValueError. 
        # It will then tell the user that they have imputed the incorrect thing. 
        # If the input is valid, the function will return a value of 1 and the input value so it would be (1,angle).
for i in (range(len(Data))):
    Test=0
    while Test==0:
        Test, Data[i]=Error_Test("float",Data[i],False,False)
        if Test==0:
            New_Data= Data_Input(i+1)
            Data[i]=New_Data[i]
      
            

#I need to find the time of flight, maximum height, and range of a projectile given the angle and velocity. 
# I will use the following formulas: cos (angle) to find out the horaizontal motion and sin(angle) to get the vertical motion.

#0=Angle, 1=Velocity, 2=Gravity, 3=Rocket Time, 4=Rocket Acceleration

Angle=NP.radians(Data[0])

Velocity=Data[1]

R_a=Data[4]

g=Data[2]

Time_Burn=Data[3]

XVi= Velocity*NP.cos(Angle)

YVi=Velocity*NP.sin(Angle)

Xa= R_a*NP.cos(Angle)

Ya=R_a*NP.sin(Angle)

Upward_Velocity= Time_Burn*(Ya-g)+YVi
Sideways_Velocity= Time_Burn*Xa+XVi


Xposition_before_burn= XVi*Time_Burn + Xa*(Time_Burn**2)/2
Yposition_before_burn= YVi*Time_Burn + (Ya-g)*(Time_Burn**2)/2 
#This is the height and track of the projectile before the rocket burns out.

Hight = (Upward_Velocity**2)/(2*g)
Hight_2= Hight +Yposition_before_burn

Time_Falling= NP.sqrt((2*Hight_2)/g)
Time_peaking= NP.sqrt((2*Hight)/g)
Range= Xposition_before_burn+Sideways_Velocity* (Time_Falling+Time_peaking)

V_Final= NP.sqrt(Sideways_Velocity**2+2*Hight_2*g)


Time_Final=Time_Burn+Time_Falling+Time_peaking

#NOTE: you will hate this h^2(2GMR-L^2-vy^2 R^2)+h(2GMR-2RL^2-2vy^2 R^3)-v^2 R^4=0

print(f"\nThe time of flight is {Time_Final:,.2f} seconds, the maximum height is {Hight_2:,.2f} meters, and the range is {Range:,.2f} meters. It is going {V_Final//1:,} m/s before it hits the ground and is")

