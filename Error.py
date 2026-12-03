#import sympy as sp
def Error_Test(Type,Func_input, Lrange,Urange):
    True_False=0
    conver={
        "int": float,
        "str": str,
        "char": str,
        "float": float
        #"eqation": "eqation" 
    }
    
    
    
    if (
        None in (Func_input,Type)
        or Type not in conver
       ):
        raise Exception("the type  has to in the conver setion of the code")
    test_type = conver.get(Type, str) 
    try:
        #Test type is str int or float. char is a str but with a length of 1.
        Func_input=test_type(Func_input)
        if Type in ( "str" , "char") :
            limit=len(Func_input)
        else:
            limit= Func_input
    
        if Lrange is not None:
            Lrange=float(Lrange)
            if Lrange>limit:
                print(f"\n{Func_input} is under the range of {Lrange}")
                raise ValueError
        if Urange is not None:
            Urange=float(Urange)
            if  Urange<limit:
                print(f"\n{Func_input} is over the range of {Urange}")
                raise ValueError
                          
        if Type =="int":
            if Func_input==int(Func_input):
                Func_input=int(Func_input)
            else:
                raise ValueError
        if Type == "char":
            if len(Func_input)!=1:
                raise ValueError
        
        return True_False+1, Func_input

#    except ZeroDivisionError:
#        print("Try again, you cannot divide by 0")
 #       return True_False,Func_input
        
    except (ValueError,TypeError,OverflowError):
        print(f"\nPlease input a {Type} and in the right range. and ranges cannot be a letter.\n\n Your inputs were upper range {Urange}, lower range {Lrange}, type you needed is {Type}, and the input was {Func_input}  \n")
        return True_False,Func_input
#NOTE: this will NOT raise a error, only return a value of 0 if the input is invalid,
#  1 will be returned if the input is valid.

