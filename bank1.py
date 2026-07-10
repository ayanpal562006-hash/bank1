import streamlit as st
from datetime import datetime


# -------------------------------------------------
# Page configuration
# -------------------------------------------------
st.set_page_config(
    page_title="Bank Management System",
    page_icon="🏦",
    layout="centered"
)


# -------------------------------------------------
# Initialize account storage
# -------------------------------------------------
if "accounts" not in st.session_state:
    st.session_state.accounts = {}


accounts = st.session_state.accounts


# -------------------------------------------------
# Helper function
# -------------------------------------------------
def current_time():
    return datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")


# -------------------------------------------------
# Application title
# -------------------------------------------------
st.title("🏦 Bank Management System")
st.write("Create accounts, deposit and withdraw money, and view transactions.")

st.divider()


# -------------------------------------------------
# Sidebar menu
# -------------------------------------------------
menu = st.sidebar.selectbox(
    "Select an Option",
    [
        "Home",
        "Create Account",
        "Deposit Money",
        "Withdraw Money",
        "Balance Enquiry",
        "Transaction History",
        "All Accounts"
    ]
)


# -------------------------------------------------
# Home page
# -------------------------------------------------
if menu == "Home":
    st.header("Welcome")

    st.info(
        "Use the sidebar menu to create an account, deposit money, "
        "withdraw money, check balance, or view transaction history."
    )

    total_accounts = len(accounts)
    total_balance = sum(
        account["balance"] for account in accounts.values()
    )

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Total Accounts", total_accounts)

    with col2:
        st.metric("Total Bank Balance", f"₹{total_balance:,.2f}")


# -------------------------------------------------
# Create account
# -------------------------------------------------
elif menu == "Create Account":
    st.header("Create New Account")

    with st.form("create_account_form"):
        name = st.text_input("Account Holder Name")
        acc_no = st.text_input("Account Number")
        initial_balance = st.number_input(
            "Initial Deposit Amount",
            min_value=0.0,
            step=100.0,
            format="%.2f"
        )

        create_button = st.form_submit_button(
            "Create Account",
            use_container_width=True
        )

    if create_button:
        name = name.strip()
        acc_no = acc_no.strip()

        if not name:
            st.error("Please enter the account holder name.")

        elif not acc_no:
            st.error("Please enter an account number.")

        elif acc_no in accounts:
            st.error("Account already exists!")

        else:
            accounts[acc_no] = {
                "name": name,
                "balance": initial_balance,
                "transactions": [
                    {
                        "type": "Account Created",
                        "amount": initial_balance,
                        "date": current_time()
                    }
                ]
            }

            st.success("Account created successfully!")
            st.balloons()

            st.write("### Account Details")
            st.write(f"**Account Holder:** {name}")
            st.write(f"**Account Number:** {acc_no}")
            st.write(f"**Initial Balance:** ₹{initial_balance:,.2f}")


# -------------------------------------------------
# Deposit money
# -------------------------------------------------
elif menu == "Deposit Money":
    st.header("Deposit Money")

    if not accounts:
        st.warning("No accounts are available. Please create an account first.")

    else:
        acc_no = st.selectbox(
            "Select Account Number",
            options=list(accounts.keys()),
            format_func=lambda number: (
                f"{number} - {accounts[number]['name']}"
            )
        )

        amount = st.number_input(
            "Deposit Amount",
            min_value=0.0,
            step=100.0,
            format="%.2f"
        )

        if st.button(
            "Deposit Money",
            type="primary",
            use_container_width=True
        ):
            if amount <= 0:
                st.error("Deposit amount must be greater than zero.")

            else:
                accounts[acc_no]["balance"] += amount

                accounts[acc_no]["transactions"].append(
                    {
                        "type": "Deposit",
                        "amount": amount,
                        "date": current_time()
                    }
                )

                st.success(f"₹{amount:,.2f} deposited successfully!")
                st.info(
                    f"Current Balance: "
                    f"₹{accounts[acc_no]['balance']:,.2f}"
                )


# -------------------------------------------------
# Withdraw money
# -------------------------------------------------
elif menu == "Withdraw Money":
    st.header("Withdraw Money")

    if not accounts:
        st.warning("No accounts are available. Please create an account first.")

    else:
        acc_no = st.selectbox(
            "Select Account Number",
            options=list(accounts.keys()),
            format_func=lambda number: (
                f"{number} - {accounts[number]['name']}"
            )
        )

        current_balance = accounts[acc_no]["balance"]

        st.info(f"Available Balance: ₹{current_balance:,.2f}")

        amount = st.number_input(
            "Withdrawal Amount",
            min_value=0.0,
            step=100.0,
            format="%.2f"
        )

        if st.button(
            "Withdraw Money",
            type="primary",
            use_container_width=True
        ):
            if amount <= 0:
                st.error("Withdrawal amount must be greater than zero.")

            elif amount > current_balance:
                st.error("Insufficient balance!")

            else:
                accounts[acc_no]["balance"] -= amount

                accounts[acc_no]["transactions"].append(
                    {
                        "type": "Withdrawal",
                        "amount": amount,
                        "date": current_time()
                    }
                )

                st.success(f"₹{amount:,.2f} withdrawn successfully!")
                st.info(
                    f"Remaining Balance: "
                    f"₹{accounts[acc_no]['balance']:,.2f}"
                )


# -------------------------------------------------
# Balance enquiry
# -------------------------------------------------
elif menu == "Balance Enquiry":
    st.header("Balance Enquiry")

    if not accounts:
        st.warning("No accounts are available.")

    else:
        acc_no = st.selectbox(
            "Select Account Number",
            options=list(accounts.keys()),
            format_func=lambda number: (
                f"{number} - {accounts[number]['name']}"
            )
        )

        account = accounts[acc_no]

        st.write("### Account Information")

        col1, col2 = st.columns(2)

        with col1:
            st.write("**Account Holder**")
            st.write(account["name"])

            st.write("**Account Number**")
            st.write(acc_no)

        with col2:
            st.metric(
                "Current Balance",
                f"₹{account['balance']:,.2f}"
            )


# -------------------------------------------------
# Transaction history
# -------------------------------------------------
elif menu == "Transaction History":
    st.header("Transaction History")

    if not accounts:
        st.warning("No accounts are available.")

    else:
        acc_no = st.selectbox(
            "Select Account Number",
            options=list(accounts.keys()),
            format_func=lambda number: (
                f"{number} - {accounts[number]['name']}"
            )
        )

        account = accounts[acc_no]

        st.write(f"**Account Holder:** {account['name']}")
        st.write(f"**Account Number:** {acc_no}")
        st.write(f"**Current Balance:** ₹{account['balance']:,.2f}")

        st.divider()

        transactions = account["transactions"]

        if transactions:
            transaction_table = []

            for index, transaction in enumerate(transactions, start=1):
                transaction_table.append(
                    {
                        "Transaction No.": index,
                        "Type": transaction["type"],
                        "Amount": f"₹{transaction['amount']:,.2f}",
                        "Date and Time": transaction["date"]
                    }
                )

            st.dataframe(
                transaction_table,
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info("No transactions found.")


# -------------------------------------------------
# Display all accounts
# -------------------------------------------------
elif menu == "All Accounts":
    st.header("All Bank Accounts")

    if not accounts:
        st.warning("No accounts are available.")

    else:
        account_table = []

        for acc_no, account in accounts.items():
            account_table.append(
                {
                    "Account Number": acc_no,
                    "Account Holder": account["name"],
                    "Balance": f"₹{account['balance']:,.2f}",
                    "Total Transactions": len(account["transactions"])
                }
            )

        st.dataframe(
            account_table,
            use_container_width=True,
            hide_index=True
        )


# -------------------------------------------------
# Footer
# -------------------------------------------------
st.divider()
st.caption("Bank Management System developed using Python and Streamlit")