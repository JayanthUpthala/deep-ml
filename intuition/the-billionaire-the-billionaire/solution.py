def typical_person(salaries):
    # salaries: one number per person in the room, in thousands
    # return the salary of a typical person
    salaries.sort()
    length = len(salaries)
    if(len(salaries)%2!=0):   return salaries[length//2]
    else:   return (salaries[length//2-1]+salaries[length//2])/2
    pass
