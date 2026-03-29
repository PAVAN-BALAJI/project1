import streamlit as st

# ------------------ PAGE CONFIG ------------------
st.set_page_config(page_title="Bank App", page_icon="🏦", layout="centered")

# ------------------ CUSTOM CSS ------------------
st.markdown("""
    <style>
        .main {
            background-color: #f5f7fa;
        }
        .stButton>button {
            background-color: #4CAF50;
            color: white;
            border-radius: 8px;
            height: 45px;
            width: 100%;
            font-size: 16px;
        }
        .stTextInput>div>div>input, .stNumberInput input {
            border-radius: 8px;
        }
        .card {
            padding: 20px;
            border-radius: 15px;
            background-color: white;
            box-shadow: 0px 4px 12px rgba(0,0,0,0.1);
            margin-bottom: 20px;
        }
    </style>
""", unsafe_allow_html=True)

# ------------------ BUSINESS LOGIC ------------------
class BankApplication:
    bank_name = 'SBI'

    def __init__(self, name, acc_num, age, mob_num, balance):
        self.name = name
        self.acc_num = acc_num
        self.age = age
        self.mob_num = mob_num
        self.balance = balance

    def withdraw(self, amount):
        if amount < self.balance:
            self.balance -= amount
            return f"✅ Withdrawn ₹{amount}"
        else:
            return "❌ Insufficient Balance"

    def deposit(self, amount):
        self.balance += amount
        return f"✅ Deposited ₹{amount}"

    def update_mob_num(self, new_num):
        self.mob_num = new_num
        return f"📱 Updated Mobile: {self.mob_num}"

    def check_balance(self):
        return f"💰 Balance: ₹{self.balance}"

# ------------------ SESSION ------------------
if "account" not in st.session_state:
    st.session_state.account = None

# ------------------ HEADER ------------------
st.markdown("<h1 style='text-align:center;'>🏦 Smart Bank App</h1>", unsafe_allow_html=True)
st.markdown("<hr>", unsafe_allow_html=True)

# ------------------ CREATE ACCOUNT ------------------
st.markdown("<div class='card'>", unsafe_allow_html=True)
st.subheader("🧾 Create Account")

col1, col2 = st.columns(2)

with col1:
    name = st.text_input("👤 Name")
    age = st.number_input("🎂 Age", min_value=1)

with col2:
    acc_num = st.text_input("🏧 Account Number")
    mob_num = st.text_input("📱 Mobile Number")

balance = st.number_input("💵 Initial Balance", min_value=0)

if st.button("Create Account"):
    if name and acc_num and mob_num:
        st.session_state.account = BankApplication(
            name, acc_num, age, mob_num, balance
        )
        st.success("🎉 Account Created Successfully!")
    else:
        st.warning("⚠️ Please fill all fields")

st.markdown("</div>", unsafe_allow_html=True)

# ------------------ OPERATIONS ------------------
if st.session_state.account:
    acc = st.session_state.account

    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader(f"👋 Welcome, {acc.name}")

    st.markdown(f"""
    **🏧 Account No:** {acc.acc_num}  
    **📱 Mobile:** {acc.mob_num}  
    """)

    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("⚙️ Bank Operations")

    option = st.selectbox(
        "Select Operation",
        ["Deposit", "Withdraw", "Check Balance", "Update Mobile"]
    )

    # Deposit
    if option == "Deposit":
        amount = st.number_input("Enter Amount", min_value=0)
        if st.button("Deposit Money"):
            st.success(acc.deposit(amount))

    # Withdraw
    elif option == "Withdraw":
        amount = st.number_input("Enter Amount", min_value=0)
        if st.button("Withdraw Money"):
            st.info(acc.withdraw(amount))

    # Balance
    elif option == "Check Balance":
        if st.button("Show Balance"):
            st.success(acc.check_balance())

    # Update Mobile
    elif option == "Update Mobile":
        new_num = st.text_input("New Mobile Number")
        if st.button("Update Number"):
            st.success(acc.update_mob_num(new_num))

    st.markdown("</div>", unsafe_allow_html=True)

# ------------------ FOOTER ------------------
st.markdown("<hr>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>Made with ❤️ using Streamlit</p>", unsafe_allow_html=True)