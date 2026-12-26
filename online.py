#electricity bill
unit = int(input('Enter the unit that you have consumed: '))

if unit <=100:
    bill = unit * 5

elif unit <=200:
    bill = unit * 7
    
else:
    bill = unit * 10
print(f'My bill is {bill}')

# Check Discount

if bill > 2000:
    discount = bill * 10/ 100
    
else:
    discount = 0
    
final_bill = bill - discount

print('Total bill :' , bill)
print('discount :', discount)
print('final bill :', final_bill)

