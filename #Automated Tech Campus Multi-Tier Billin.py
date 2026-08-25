#Automated Tech Campus Multi-Tier Billing & Pass Engine
print("-------------------------------------------------------------------------------------------------")
print("-------------------------------------------------------------------------------------------------")
print("                          SMARTCAMPUS UTILITY & ACCESS PASS GENERATOR")
print("-------------------------------------------------------------------------------------------------")
print("-------------------------------------------------------------------------------------------------")
BaseFeeUG=500
BaseFeePG=350
Fee_Staff_Resident=800
BaseFee_Staff_Visiting=1200
twowheeler=200
fourwheeler=600
peakhourcharge=150
#--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
m=0 # TOTAL money count variable
v=0 #VEHICLE money variable
e=0 #ELECTRICITY money variable
p=0 #PEAK HOUR money variable
f=0 #fixed service charge variable
user="" #for checking in the end to get the output
#--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
a=input("Enter the user category (1:Student,2:Faculty/Staff):-")
if a=="1":
    a="Student"
    b=input("Enter the sub category (UG/PG):-")
    if b=="UG":
        b="UG"
          #ASKING FOR CGPA AND CALCULATING THE BASE FEE ACCORDING TO CGPA
        c=float(input("Enter your CGPA (must be between(0.0-10.0)):- "))
        if (c>=8.5)and(c<=10.00) :
            BaseFeeUG=BaseFeeUG-BaseFeeUG*0.2
        elif (c>=7.5)and(c<=8.49):
            BaseFeeUG=BaseFeeUG-BaseFeeUG*0.1
        else:
            print("[ERROR]:CGPA must be between 0.00 to 10.00")
            exit()
          #ASKING FOR VEHICLE TYPE AND CALCULATING THE BASE FEE ACCORDING TO VEHICLE TYPE
        d=int(input ("Select Vehicle Parking Permit (0:None , 2:Two wheeler,4:Four wheeler):-"))
        if d==0:
            v=0
            m=v
        elif d==2:
            v=200
            m=v
        elif d==4:
            v=600
            p=v+peakhourcharge
        else:
            print("[ERROR]:Vehicle opted is unclassified")
            exit()
          #ASKING FOR ELECTRICITY CONSUMMPTION
        e=int(input("Enter your monthly electricity  consumption(in kWh):-"))
        if e<=100:
            fixed_service_charge=50
            f=fixed_service_charge
            e=e*3.00+f
        elif (e>=101)and(e<=300):
            fixed_service_charge=100
            f=fixed_service_charge
            e=(100 * 3) + ((e - 100) * 5)+f
        elif (e>=301)and(e<=500):
            fixed_service_charge=150
            f=fixed_service_charge
            e=(100 * 3) + (200 * 5) +(200*7.50) + ((e - 300) * 7.5)+f
        else:
            fixed_service_charge=200
            f=fixed_service_charge
            e=(100 * 3) + (200 * 5) +(200*7.50) + ((e - 300) * 7.5)+f
         #total money calculation
        m=BaseFeeUG+p+e
    elif b=="PG":
        b="PG"
        #ASKING FOR CGPA AND CALCULATING THE BASE FEE ACCORDING TO CGPA
        c=float(input("Enter your CGPA (must be between(0.0-10.0)):- "))
        if (c>=8.5)and(c<=10.00) :
            BaseFeePG=BaseFeePG-BaseFeePG*0.2
        elif (c>=7.5)and(c<=8.49):
            BaseFeePG=BaseFeePG-BaseFeePG*0.1
        else:
            print("[ERROR]:CGPA must be between 0.00 to 10.00")
            exit()
        #ASKING FOR VEHICLE TYPE AND CALCULATING THE BASE FEE ACCORDING TO VEHICLE TYPE
        d=int(input ("Select Vehicle Parking Permit (0:None , 2:Two wheeler,4:Four wheeler):-"))
        if d==0:
            v=0
            m=v
        elif d==2:
            v=200
            m=v
        elif d==4:
            v=600
            p=v+peakhourcharge
        else:
            print("[ERROR]:Vehicle opted is unclassified")
            exit()
          #ASKING FOR ELECTRICITY CONSUMMPTION
        e=int(input("Enter your monthly electricity  consumption(in kWh):-"))
        if e<=100:
            fixed_service_charge=50
            f=fixed_service_charge
            e=e*3.00+f
        elif (e>=101)and(e<=300):
            fixed_service_charge=100
            f=fixed_service_charge
            e=(100 * 3) + ((e - 100) * 5)+f
        elif (e>=301)and(e<=500):
            fixed_service_charge=150
            f=fixed_service_charge
            e=(100 * 3) + (200 * 5) +(200*7.50) + ((e - 300) * 7.5)+f
        else:
            fixed_service_charge=200
            f=fixed_service_charge
            e=(100 * 3) + (200 * 5) +(200*7.50) + ((e - 300) * 7.5)+f
        m=BaseFeePG+p+e
    else:
        print("[ERROR]:Wrong subcategory have been choosen")
        exit()
#FACULTY/STAFF calculation
elif a=="2":
    a="Faculty"
    f=int(input("work experience(in yrs):-"))
    g=input("Enter the sub category (Resident or Visiting):-")
    if g=="Resident":
        g="Resident"
        if  f>10:
            Fee_Staff_Resident = Fee_Staff_Resident-Fee_Staff_Resident*0.15
        else:
            print("") 
        d=int(input ("Select Vehicle Parking Permit (0:None , 2:Two wheeler,4:Four wheeler):-"))
        if d==0:
            v=0
            m=v
        elif d==2:
            v=200
            m=v
        elif d==4:
            v=600
            p=v 
        else:
            print("[ERROR]:Vehicle opted is unclassified")
            exit()
         #ASKING FOR ELECTRICITY CONSUMMPTION        
        e=int(input("Enter your monthly electricity  consumption(in kWh):-"))
        if e<=100:
            fixed_service_charge=50
            f=fixed_service_charge
            e=e*3.00+f
        elif (e>=101)and(e<=300):
            fixed_service_charge=100
            f=fixed_service_charge
            e=(100 * 3) + ((e - 100) * 5)+f
        elif (e>=301)and(e<=500):
            fixed_service_charge=150
            f=fixed_service_charge
            e=(100 * 3) + (200 * 5) +(200*7.50) + ((e - 300) * 7.5)+f
        else:
            fixed_service_charge=200
            f=fixed_service_charge
            e=(100 * 3) + (200 * 5) +(200*7.50) + ((e - 300) * 7.5)+f
        m=Fee_Staff_Resident+v+e
        print(m)
    elif g=="Visiting":
        g="Visiting"
        if  f>10:
            BaseFee_Staff_Visiting = BaseFee_Staff_Visiting-BaseFee_Staff_Visiting*0.15
        else:
            print("")
        d=int(input ("Select Vehicle Parking Permit (0:None , 2:Two wheeler,4:Four wheeler):-"))
        if d==0:
            v=0
            m=v            
        elif d==2:
            v=200
            m=v            
        elif d==4:
            v=600            
        else:
            print("[ERROR]:Vehicle opted is unclassified")
            exit()
          #ASKING FOR ELECTRICITY CONSUMMPTION
        e=int(input("Enter your monthly electricity  consumption(in kWh):-"))
        if e<=100:
            fixed_service_charge=50
            f=fixed_service_charge
            e=e*3.00+f
        elif (e>=101)and(e<=300):
            fixed_service_charge=100
            f=fixed_service_charge
            e=(100 * 3) + ((e - 100) * 5)+f
        elif (e>=301)and(e<=500):
            fixed_service_charge=150
            f=fixed_service_charge
            e=(100 * 3) + (200 * 5) +(200*7.50) + ((e - 300) * 7.5)+f
        else:
            fixed_service_charge=200
            f=fixed_service_charge
            e=(100 * 3) + (200 * 5) +(200*7.50) + ((e - 300) * 7.5)+f
        m=BaseFee_Staff_Visiting+v+e
else:
    print("[ERROR]:Incorrect category have been chosen")
    exit()
print("-------------------------------------------------------------------------------------------------")
print("-------------------------------------------------------------------------------------------------")
print("                                          Calculated Invoice Breakdown                           ")
if (a=="Student")and (b=="UG"):
    print("Base Fee for UG Student: ",500)
    if (c>=8.5)and(c<=10.00):

        print("Merit Discount (20%) :  ",100)
    elif (c>=7.5)and(c<=8.49):
            print("Merit Discount (10%) : ",50)
    print("Vehicle Parking Fee: ",v)
    print("Student Peak Surcharge: ",peakhourcharge)
    print("Net Pass & Parking Total",BaseFeeUG+v+peakhourcharge)
    print("-----------------------------------------------------------")
    print("Electricity Bill: ",e)
    print("-----------------------------------------------------------")
    print("Total Amount Payable: ",m)
    print("-----------------------------------------------------------")
    print("-----------------------------------------------------------")
elif (a=="Student")and (b=="PG"):
    print("Base Fee for PG Student: ",350)
    if (c>=8.5)and(c<=10.00):
            print("Merit Discount (20%) :  ",100)
    elif (c>=7.5)and(c<=8.49):
            print("Merit Discount (20%) : ",50)
    print("Vehicle Parking Fee: ",v)
    print("Student Peak Surcharge: ",peakhourcharge)
    print("Net Pass & Parking Total",BaseFeePG+v+peakhourcharge)
    print("-----------------------------------------------------------")
    print("Electricity Bill: ",e)
    print("-----------------------------------------------------------")
    print("Total Amount Payable: ",m)
    print("-----------------------------------------------------------")
    print("-----------------------------------------------------------")
elif (a=="Faculty")and (g=="Resident"):
    print("Base Fee for Faculty/Staff Resident: ",800)
    if  f>10:
        print("Experience Discount (15%) :  ",800*0.15)
    print("Vehicle Parking Fee: ",v)
    print("Net Pass & Parking Total", Fee_Staff_Resident + v)
    print("-----------------------------------------------------------")
    print("Electricity Bill: ",e+f)
    print("-----------------------------------------------------------")
    print("Total Amount Payable: ",m)
    print("-----------------------------------------------------------")
    print("-----------------------------------------------------------")
elif (a=="Faculty")and (g=="Visiting"):
    print("Base Fee for Faculty/Staff Visiting: ",1200)
    if  f>10:
        print("Experience Discount (15%) :  ",1200*0.15)
    print("Vehicle Parking Fee: ",v)
    print("Net Pass & Parking Total", BaseFee_Staff_Visiting + v)
    print("-----------------------------------------------------------")
    print("Electricity Bill: ",e)
    print("-----------------------------------------------------------")
    print("Total Amount Payable: ",m)
    print("-----------------------------------------------------------")
    print("-----------------------------------------------------------")
else:
    exit()