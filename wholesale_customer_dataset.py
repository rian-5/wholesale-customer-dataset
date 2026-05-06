def print_score(score,size):
    global value
   
    for point in score:
        value=point+size
        print(f"{point} added to {value}")
            
my_list=[1,2,4,4]
print_score(my_list,10)
            
print(type(my_list))