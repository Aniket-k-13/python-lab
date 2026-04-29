L= [2,19,24,56,77,59,90,62,46]
even_list=[]
odd_list=[]
for i in L:
    if i%2==0:
        even_list.append(i)
    else:
        odd_list.append(i)
        print("even numbers:",even_list)
        print("odd numbers:",odd_list)