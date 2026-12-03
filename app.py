"""BANK MANAGEMENT PROJECT - Streamlit UI
Run with:  streamlit run bank_streamlit.py
Uses the same data.json format as the terminal and Tkinter versions.
"""
import json
import random
import string

import streamlit as st

DB_FILE = "data.json"


# ----------------------------------------------------------------------
# Backend logic
# ----------------------------------------------------------------------
class Bank:
    def __init__(self, filename=DB_FILE):
        self.filename = filename
        self.data = []
        self._load()

    def _load(self):
        try:
            with open(self.filename, "r") as fs:
                self.data = json.loads(fs.read())
        except (FileNotFoundError, json.JSONDecodeError):
            self.data = []

    def _save(self):
        with open(self.filename, "w") as fs:
            fs.write(json.dumps(self.data, indent=2))

    def _generate_accountno(self):
        existing = {u["accountNo."] for u in self.data}
        while True:
            digits = random.choices(string.digits, k=3)
            alpha = random.choices(string.ascii_letters, k=2)
            special = random.choices("!@#$%^&*()", k=2)
            acc = digits + alpha + special
            random.shuffle(acc)
            acc = "".join(acc)
            if acc not in existing:
                return acc

    def find(self, accountno, pin):
        for u in self.data:
            if u["accountNo."] == accountno.strip() and str(u["pin"]) == str(pin).strip():
                return u
        return None

    def create_account(self, name, age, contact, email, pin):
        info = {
            "name": name,
            "age": age,
            "contact": contact,
            "email": email,
            "pin": pin,
            "accountNo.": self._generate_accountno(),
            "balance": 0,
        }
        self.data.append(info)
        self._save()
        return info

    def change_balance(self, user, delta):
        user["balance"] += delta
        self._save()

    def update(self, user, changes):
        user.update(changes)
        self._save()

    def delete(self, user):
        self.data.remove(user)
        self._save()


# ----------------------------------------------------------------------
# UI helpers
# ----------------------------------------------------------------------
def login_fields():
    """Draw account no. + PIN inputs and return their values."""
    c1, c2 = st.columns(2)
    acc = c1.text_input("Account No.")
    pin = c2.text_input("PIN", type="password")
    return acc, pin


def authenticate(bank, acc, pin):
    if not acc.strip() or not pin.strip():
        st.warning("Enter account number and PIN.")
        return None
    user = bank.find(acc, pin)
    if user is None:
        st.error("No such user exists (check account no. / PIN).")
    return user


# ----------------------------------------------------------------------
# Pages
# ----------------------------------------------------------------------
def page_create(bank):
    st.subheader("Create Account")
    with st.form("create_form", clear_on_submit=False):
        name = st.text_input("Name")
        c1, c2 = st.columns(2)
        age = c1.number_input("Age", min_value=0, max_value=120, step=1, value=18)
        contact = c2.text_input("Contact")
        email = st.text_input("Email")
        pin = st.text_input("4-digit PIN", type="password", max_chars=4)
        submitted = st.form_submit_button("Create Account")

    if not submitted:
        return
    if not name.strip() or not email.strip():
        st.warning("Name and email are required.")
    elif not contact.strip().isdigit():
        st.warning("Contact must be a number.")
    elif age < 18:
        st.error("Account cannot be created (age under 18).")
    elif not (pin.isdigit() and len(pin) == 4):
        st.error("PIN must be exactly 4 digits.")
    else:
        info = bank.create_account(name.strip(), int(age), int(contact), email.strip(), int(pin))
        st.success("Bank account created successfully!")
        st.info(f"Your account number: **{info['accountNo.']}**  \nSave it - you need it to log in.")
        st.balloons()


def page_money(bank, mode):
    st.subheader("Deposit Money" if mode == "deposit" else "Withdraw Money")
    with st.form(f"{mode}_form", clear_on_submit=True):
        acc, pin = login_fields()
        amount = st.number_input("Amount", min_value=0, step=100, value=0)
        submitted = st.form_submit_button(mode.capitalize())

    if not submitted:
        return
    user = authenticate(bank, acc, pin)
    if not user:
        return
    if amount <= 0:
        st.warning("Enter an amount greater than 0.")
        return
    if mode == "withdraw" and amount > user["balance"]:
        st.error(f"Insufficient funds. Your balance is only {user['balance']}.")
        return

    bank.change_balance(user, amount if mode == "deposit" else -amount)
    verb = "Deposited" if mode == "deposit" else "Withdrew"
    st.success(f"{verb} {amount}.")
    st.metric("New balance", user["balance"])


def page_details(bank):
    st.subheader("Account Details")
    with st.form("details_form"):
        acc, pin = login_fields()
        submitted = st.form_submit_button("Show Details")
    if not submitted:
        return
    user = authenticate(bank, acc, pin)
    if not user:
        return
    st.metric("Balance", user["balance"])
    st.table({k: [v] for k, v in user.items() if k not in ("pin", "balance")})


def page_update(bank):
    st.subheader("Update Details")
    st.caption("Leave a field empty if you don't want to change it. "
               "Account number and balance cannot be changed.")
    with st.form("update_form", clear_on_submit=True):
        acc, pin = login_fields()
        name = st.text_input("New Name")
        c1, c2 = st.columns(2)
        age = c1.text_input("New Age")
        contact = c2.text_input("New Contact")
        email = st.text_input("New Email")
        new_pin = st.text_input("New PIN", type="password", max_chars=4)
        submitted = st.form_submit_button("Update Details")

    if not submitted:
        return
    user = authenticate(bank, acc, pin)
    if not user:
        return

    changes = {}
    if name.strip():
        changes["name"] = name.strip()
    if email.strip():
        changes["email"] = email.strip()
    if age.strip():
        if not age.strip().isdigit() or int(age) < 18:
            return st.error("Age must be a number, 18 or above.")
        changes["age"] = int(age)
    if contact.strip():
        if not contact.strip().isdigit():
            return st.error("Contact must be a number.")
        changes["contact"] = int(contact)
    if new_pin.strip():
        if not (new_pin.isdigit() and len(new_pin) == 4):
            return st.error("PIN must be exactly 4 digits.")
        changes["pin"] = int(new_pin)

    if not changes:
        st.info("Nothing to update.")
    else:
        bank.update(user, changes)
        st.success("Details updated successfully.")


def page_delete(bank):
    st.subheader("Delete Account")
    with st.form("delete_form", clear_on_submit=True):
        acc, pin = login_fields()
        confirm = st.checkbox("I really want to delete my account")
        submitted = st.form_submit_button("Delete Account")

    if not submitted:
        return
    user = authenticate(bank, acc, pin)
    if not user:
        return
    if not confirm:
        st.info("Bypassed - tick the confirmation box to delete.")
        return
    bank.delete(user)
    st.success("User deleted successfully.")


# ----------------------------------------------------------------------
# Main
# ----------------------------------------------------------------------
def main():
    st.set_page_config(page_title="Bank Management System", page_icon="🏦")
    st.title("🏦 Bank Management System")

    # Streamlit reruns this script on every click, so reload data each time.
    bank = Bank()

    menu = st.sidebar.radio(
        "Menu",
        ["Create Account", "Deposit", "Withdraw", "Account Details", "Update Details", "Delete Account"],
    )
    st.sidebar.caption(f"Total accounts: {len(bank.data)}")

    if menu == "Create Account":
        page_create(bank)
    elif menu == "Deposit":
        page_money(bank, "deposit")
    elif menu == "Withdraw":
        page_money(bank, "withdraw")
    elif menu == "Account Details":
        page_details(bank)
    elif menu == "Update Details":
        page_update(bank)
    else:
        page_delete(bank)


main()