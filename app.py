import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# --- Config ---
st.set_page_config(page_title="ExpenseBot", layout="wide")

# --- Custom CSS ---
st.markdown("""
    <style>
    .main {
        background: linear-gradient(to right, #4facfe, #00f2fe);
        border-radius: 12px;
        padding: 20px;
    }
    h1 {
        color: white;
        text-align: center;
    }
    .stButton button {
        background-color: #4CAF50;
        color: white;
        font-size: 16px;
        border-radius: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# --- Login system ---
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

if not st.session_state["logged_in"]:
    st.title("🔐 Login to ExpenseBot")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if email == "nytr2007@gmail.com" and password == "1234":
            st.session_state["logged_in"] = True
            st.success("Login successful! Use sidebar to navigate.")
        else:
            st.error("Invalid email or password")

else:
    # --- Navigation Menu ---
    menu = ["Home", "Chatbot", "Logout"]
    choice = st.sidebar.radio("Navigate", menu)

    if choice == "Home":
        st.title("💸 ExpenseBot – Smart AI Expense Tracker")
        st.subheader("Track | Categorize | Visualize Your Spending")

        st.write("""
        ## 🚀 What is ExpenseBot?
        ExpenseBot is your personal AI-powered assistant to **track, categorize, and visualize expenses**.

        ✔ Upload your bank statements (PDF / Excel / Images)  
        ✔ AI automatically categorizes expenses (Food, Transport, Entertainment, etc.)  
        ✔ Get interactive summaries (Daily / Monthly / Yearly)  
        ✔ View stunning visual charts  
        """)

        st.write("#### 👥 About Team")
        st.write("Team Number: _______")  
        st.write("Team Name: _______")  
        st.write("Location: _______")  
        st.write("Contact: _______")  

        st.write("#### 📩 Contact Us")
        st.write("For queries, email: example@email.com")

    elif choice == "Chatbot":
        st.write("### 💬 Expense Chatbot")

        try:
            categories = pd.read_excel("Expensebot.xlsx", sheet_name="Sheet1")

            mapping = {}
            for col in categories.columns:
                for item in categories[col].dropna():
                    mapping[item.lower()] = col

            transactions = st.text_area("Enter your expenses (comma separated):",
                                        "Netflix, Barbeque Nation, Amazon Prime Video, Applebee’s")

            if st.button("Analyze"):
                transactions = [t.strip() for t in transactions.split(",")]

                results = {}
                for t in transactions:
                    cat = mapping.get(t.lower(), "Other")
                    results[cat] = results.get(cat, 0) + 1

                summary = pd.DataFrame(list(results.items()), columns=["Category", "Count"])
                st.write("### 📊 Expense Summary")
                st.dataframe(summary)

                fig, ax = plt.subplots()
                summary.plot.pie(y="Count", labels=summary["Category"], autopct="%1.1f%%", ax=ax, legend=False)
                st.pyplot(fig)
        except Exception as e:
            st.error(f"Error loading data: {e}")

    elif choice == "Logout":
        st.session_state["logged_in"] = False
        st.success("You have been logged out.")
