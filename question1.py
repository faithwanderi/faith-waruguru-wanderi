name = (input("enter your name:"))
AdmNo = (input("enter AdmNO"))
classs = (input("enter your class"))
fees = float(input("enter your fees"))
amountpaid=float(input("enter amount paid"))
feebalance = fees-amountpaid
if (feebalance >5000):
    print("no meal card allocated")
elif (feebalance>=2000):
         print("one week meal card")
elif (feebalance <2000):
    print("one month meal card")
else:
   print("full term meal card")





