sub1 = float(input("Enter the first subject: "))
sub2 = float(input("Enter the second subject: "))
sub3 = float(input("Enter the third subject: "))
sub4 = float(input("Enter the fifth subject: "))
sub5 = float(input("Enter the sixth subject: "))

avg = (sub1+sub2+sub3+sub4+sub5)/5
percentage = ((sub1+sub2+sub3+sub4+sub5)/500)*100

print('avg',format(avg,'.2f'))
print('percentage',format(percentage,'.2f'))

if percentage <100 and percentage>90 :
    print('distintion')
elif percentage < 90 and percentage >80 :
    print('first class')
elif percentage < 80 and percentage >70 :
    print('second class')
elif percentage < 70  and percentage <60 :
    print('third class')
else:
    print('fail')
    