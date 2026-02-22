# import json
# from pathlib import Path
# import random
# import string
# class bank:
#     database="data.json"
#     data=[]
#     try:
#         if Path (database).exists():
#             with open(database,"r")as fs:
#                 data = json.load (fs)
#                 print(data)
#         else:
#             print("no such file exists ")      
#     except Exception as err :
#         print ("the error occured")

#     @classmethod
#     def __update(cls): 
#         with open (cls.database,"w")as fs:
#             fs.write(json.dumps(cls.data,indent=4))
#     @staticmethod
#     def __generateacc():
#         # to find the random account number 
#         digit=random.choices(string.digits,k=4)
#         alpha=random.choices(string.ascii_letters,k=4)
#         id=alpha+digit
#         random.shuffle(id)
#         return"".join(id)
    


#     def createaccount(self):
#         info ={
#             'name':input("enter your name "),
#             "age" :int(input("enter your age")),
#             "email":(input("enter your email")),
#             "pin" :int(input("enter your pin")),
#             "phone" :(input("enter your phone no ")),
#             "accountno": bank.generateacc(),
#             "balance":0
#         }  
#         if info["age"]>18 and len(str(info["pin"]))==4 and len(str(info["phone"]))==10: 
#             bank.data.append(info)
#             bank.update()
#             print(bank.data)



#     def deposit(self):
#         acc=input("enter your account no ").strip()
#         pin=int(input("enter the pin"))
#         userdata=[i for i in bank.data if acc ==i.get("accountno")and pin == i.get("pin") ] 
#         print(userdata)      
#         if userdata ==False:
#             print("not a user ")
#             return
#         else :
#             amount=int(input("enter the amount ")) 
#             if amount<=0:
#                 print("invalid input")
#             else:   
#                 userdata[0]["balance"]+=amount
#                 print("amount credited")
#                 bank.__update()  

#     def withdraw(self):
#         acc=input("enter your account no ").strip()
#         pin=int(input("enter the pin"))
#         amount=int(input("enter the amount to withdraw ")) 
#         # for i in bank.data :
#             # if acc ==[i]["accountno"]and pin == [i]["pin"]:
#             #     print ("user")
#             #     print(i)
#             # else:
#             #     print("not a user")
#         userdata=[i for i in bank.data if acc ==i.get("accountno")and pin ==  i.get("pin")and amount<=i.get("balance") ] 
#         print(userdata)      
#         if  userdata == False:
#             print("not a user ")
#             return
#         if amount<=0:
#             print("invalid")
#         elif amount>10000:
#             print("amount is greater than limit")    
#         else :
#             if userdata[0]["balance"] > amount:
#                 userdata[0]["balance"]-=amount
#                 print("amount debited")
#                 bank.__update()
#                 # print()  yaha par ham phir se show karna chahe to kya karenge 



#     def deleteuser(self):
#         acc=input("enter your account no ").strip()
#         pin=int(input("enter the pin"))
#         userdata=[i for i in bank.data if acc ==i.get("accountno")and pin ==  i.get("pin") ] 
#         print(userdata)      
#         if  userdata == False:
#             print("not a user ")
#         else:
#             print("Are u sure to delete your account yes\no")
#             choice=input ("enter your choice in yes or no ")
#             if choice =="yes"or"YES"or"Yes":
#                 ind=bank.data.index(userdata[0]) 
#                 bank.data.pop(ind)
#                 print("account deleted succesfully")
#                 bank.__update()
#             else:
#                 print("the operation terminated")       



#     def updateuser(self):
#         acc=input("enter your account no ").strip()
#         pin=int(input("enter the pin"))
#         userdata=[i for i in bank.data if acc ==i.get("accountno")and pin ==  i.get("pin") ] 
#         print(userdata)      
#         if  userdata == False:
#             print("not a user ")
#         else:
#             print("account no and balance cant be changed ")  
#             print("enter your details to update")  
#             newdata={
#                 'name':input("enter your name "),
#                 "email":(input("enter your email")),
#                 "pin" :(input("enter your pin")),
#                 "phone" :(input("enter your phone no ")),
#             }  
#             if newdata["name"]=="":
#                 newdata["name"]=userdata[0]["name"]
#             if newdata["email"]=="":
#                 newdata["email"]=userdata[0]["email"]
#             if newdata["pin"]=="":
#                 newdata["pin"]=userdata[0]["pin"]
#             if newdata["phone"]=="":
#                 newdata["phone"]=userdata[0]["phone"] 
#             else:
#                 newdata["phone"]=int(userdata[0]["phone"] )     
#             newdata["accountno"]=userdata[0]["accountno"] 
#             newdata["balance"]=userdata[0]["balance"] 
#             # for i in userdata[0]:
#             #     if i in newdata:
#             #         userdata[0][i]=newdata[i]
#             userdata[0].update(newdata)
#             bank.__update()
#         print("the user data update successfully")               



#     def details(self):
#         acc=input("enter your account no ").strip()
#         pin=int(input("enter the pin"))
#         userdata=[i for i in bank.data if acc ==i.get("accountno")and pin == i.get("pin") ] 
#         print(userdata)      
#         if  userdata == False:
#             print("not a user ")
#             return
#         else :  
#             for i in userdata[0]:
#                 print(i,userdata[0][i])           


                           

# obj= bank()
# # obj.deposit()
# # obj.createaccount()
# # obj.details()
# # obj.withdraw()



# #jab index hatana ho to pop or element hatan ho to remove 




# while True:
#     print("\n===== bank Management System =====")
#     print("1. creating account ")
#     print("2. for deposite ")
#     print("3. for withdraw")
#     print("4. Delete user")
#     print("5. update user")
#     print("6. the details of user")
#     print("7. Exit")

#     choice = int(input("Enter Choice: "))

#     if choice == 1:
#         obj.createaccount()
#     elif choice == 2:
#         obj.deposit()
#     elif choice == 3:
#       obj.withdraw()
#     elif choice == 4:
#         obj.deleteuser()
#     elif choice == 5:
#         obj.updateuser()  
#     elif choice == 6:
#       obj.details()      
#     elif choice == 7:
#         print("Exiting Program...")
#         break
#     else:
#         print("Invalid Choice")


import streamlit as st
import json
from pathlib import Path
import random
import string

# ---------------------- Backend Logic ----------------------
class Bank:
    database = "data.json"

    def __init__(self):
        self.data = self._load()

    def _load(self):
        if Path(self.database).exists():
            with open(self.database, "r") as f:
                return json.load(f)
        return []

    def _save(self):
        with open(self.database, "w") as f:
            json.dump(self.data, f, indent=4)

    def _generate_acc(self):
        digit = random.choices(string.digits, k=4)
        alpha = random.choices(string.ascii_letters, k=4)
        acc = alpha + digit
        random.shuffle(acc)
        return "".join(acc)

    def create_account(self, name, age, email, pin, phone):
        if age < 18:
            return False, "❌ Age must be 18+"
        if len(pin) != 4:
            return False, "❌ PIN must be 4 digits"
        if len(phone) != 10:
            return False, "❌ Phone must be 10 digits"

        account = {
            "name": name,
            "age": age,
            "email": email,
            "pin": pin,
            "phone": phone,
            "accountno": self._generate_acc(),
            "balance": 0
        }

        self.data.append(account)
        self._save()
        return True, account["accountno"]

    def get_user(self, acc, pin):
        for user in self.data:
            if user["accountno"] == acc and user["pin"] == pin:
                return user
        return None

    def deposit(self, acc, pin, amount):
        user = self.get_user(acc, pin)
        if not user:
            return False, "❌ Invalid credentials"
        if amount <= 0:
            return False, "❌ Invalid amount"

        user["balance"] += amount
        self._save()
        return True, user["balance"]

    def withdraw(self, acc, pin, amount):
        user = self.get_user(acc, pin)
        if not user:
            return False, "❌ Invalid credentials"
        if amount > user["balance"]:
            return False, "❌ Insufficient balance"
        if amount > 10000:
            return False, "❌ Limit is ₹10,000"

        user["balance"] -= amount
        self._save()
        return True, user["balance"]

    def delete_user(self, acc, pin):
        user = self.get_user(acc, pin)
        if not user:
            return False

        self.data.remove(user)
        self._save()
        return True

    def update_user(self, acc, pin, name, email, new_pin, phone):
        user = self.get_user(acc, pin)
        if not user:
            return False

        if name:
            user["name"] = name
        if email:
            user["email"] = email
        if new_pin:
            user["pin"] = new_pin
        if phone:
            user["phone"] = phone

        self._save()
        return True

bank = Bank()

# ---------------------- Modern UI Styling ----------------------
st.set_page_config(page_title="SmartBank", page_icon="💳", layout="wide")

st.markdown("""
<style>
body {background-color: #0f172a;}
.main {background: linear-gradient(135deg,#0f172a,#111827);} 

h1, h2, h3 {color: #e0f2fe;}

.stButton>button {
    background: linear-gradient(90deg,#38bdf8,#6366f1);
    color: white;
    border-radius: 12px;
    height: 3em;
    font-size:16px;
    border: none;
}

.stTextInput>div>div>input {
    border-radius: 10px;
}

.card {
    padding: 20px;
    border-radius: 16px;
    background: rgba(255,255,255,0.05);
    backdrop-filter: blur(10px);
    box-shadow: 0 8px 32px rgba(0,0,0,0.3);
}
</style>
""", unsafe_allow_html=True)

st.title("💳 SmartBank Dashboard")
st.caption("✨ Fast • Secure • Minimal • Modern")

menu = st.sidebar.radio("📂 Navigation", [
    "🏦 Create Account",
    "💰 Deposit",
    "💸 Withdraw",
    "📝 Update Profile",
    "🗑 Delete Account",
    "📊 View Details"
])

# ---------------------- Create Account ----------------------
if menu == "🏦 Create Account":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("✨ Open Your Digital Account")

    col1, col2 = st.columns(2)

    with col1:
        name = st.text_input("👤 Full Name")
        age = st.number_input("🎂 Age", min_value=1)
        email = st.text_input("📧 Email")

    with col2:
        pin = st.text_input("🔐 4 Digit PIN")
        phone = st.text_input("📱 Phone Number")

    if st.button("🚀 Create Account"):
        success, msg = bank.create_account(name, age, email, pin, phone)
        if success:
            st.success(f"✅ Account Created Successfully!\n\n💳 Account Number: {msg}")
        else:
            st.error(msg)

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------------- Deposit ----------------------
elif menu == "💰 Deposit":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("💰 Add Money")

    acc = st.text_input("💳 Account Number")
    pin = st.text_input("🔐 PIN")
    amount = st.number_input("💵 Amount", min_value=1)

    if st.button("➕ Deposit Now"):
        success, msg = bank.deposit(acc, pin, amount)
        if success:
            st.success(f"✅ Deposited! Current Balance: ₹{msg}")
        else:
            st.error(msg)

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------------- Withdraw ----------------------
elif menu == "💸 Withdraw":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("💸 Withdraw Funds")

    acc = st.text_input("💳 Account Number")
    pin = st.text_input("🔐 PIN")
    amount = st.number_input("💵 Amount", min_value=1)

    if st.button("🏧 Withdraw"):
        success, msg = bank.withdraw(acc, pin, amount)
        if success:
            st.success(f"✅ Withdraw Successful! Balance: ₹{msg}")
        else:
            st.error(msg)

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------------- Update ----------------------
elif menu == "📝 Update Profile":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("📝 Update Your Information")

    acc = st.text_input("💳 Account Number")
    pin = st.text_input("🔐 Current PIN")

    name = st.text_input("👤 New Name")
    email = st.text_input("📧 New Email")
    new_pin = st.text_input("🔑 New PIN")
    phone = st.text_input("📱 New Phone")

    if st.button("♻ Update"):
        if bank.update_user(acc, pin, name, email, new_pin, phone):
            st.success("✅ Profile Updated Successfully")
        else:
            st.error("❌ Invalid Credentials")

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------------- Delete ----------------------
elif menu == "🗑 Delete Account":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("⚠ Delete Your Account")

    acc = st.text_input("💳 Account Number")
    pin = st.text_input("🔐 PIN")

    if st.button("❌ Permanently Delete"):
        if bank.delete_user(acc, pin):
            st.success("✅ Account Deleted")
        else:
            st.error("❌ Invalid Credentials")

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------------- Details ----------------------
elif menu == "📊 View Details":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("📊 Account Overview")

    acc = st.text_input("💳 Account Number")
    pin = st.text_input("🔐 PIN")

    if st.button("🔎 View Details"):
        user = bank.get_user(acc, pin)
        if user:
            st.metric("💰 Current Balance", f"₹{user['balance']}")
            st.json(user)
        else:
            st.error("❌ Invalid Credentials")

    st.markdown('</div>', unsafe_allow_html=True)
