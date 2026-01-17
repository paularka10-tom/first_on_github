limit=int(input("Mention the upper limit: ")) 

for a in range(1,limit+1):          #looping with first variable
    for b in range(a,limit+1):          #looping with second avriable for every first v. in (0,limit)
        c_square = a**2+b**2        #finding c square
        c = int(c_square**.5)       #finding c value

        if (c>limit):               #checking when largest variable reaches limit
            break
        if (c*c == c_square):       #for every first and second v, print out a,b,c
            print(f"{a},{b},{c}")
