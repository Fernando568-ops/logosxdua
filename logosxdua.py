import streamlit as st
import requests

# =====================================
# PAGE
# =====================================

st.set_page_config(page_title="Financial AI Analyzer")

st.title("💼 Financial AI Analyzer")

st.write("Analyze Cash Conversion Cycle using AI")

# =====================================
# INPUTS
# =====================================

revenue = st.number_input("Revenue", min_value=0.0)
cogs = st.number_input("COGS", min_value=0.0)
accounts_receivable = st.number_input("Accounts Receivable", min_value=0.0)
inventory = st.number_input("Inventory", min_value=0.0)
accounts_payable = st.number_input("Accounts Payable", min_value=0.0)

# =====================================
# FUNCTIONS
# =====================================

def calculate_dso(ar, revenue):
    if revenue == 0:
        return 0
    return (ar / revenue) * 365


def calculate_dio(inv, cogs):
    if cogs == 0:
        return 0
    return (inv / cogs) * 365


def calculate_dpo(ap, cogs):
    if cogs == 0:
        return 0
    return (ap / cogs) * 365


def calculate_ccc(dso, dio, dpo):
    return dso + dio - dpo


# =====================================
# AI FUNCTION
# =====================================

def ai_analysis(dso, dio, dpo, ccc):

    api_key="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"
    API_KEY = st.secrets(api_key)


    prompt = f"""
You are a professional financial analyst.

Analyze the following metrics:

DSO: {dso:.2f}
DIO: {dio:.2f}
DPO: {dpo:.2f}
CCC: {ccc:.2f}

Provide:
1. Diagnosis
2. Risks
3. Recommendations
"""

    try:

        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "meta-llama/llama-3-8b-instruct",
                "messages": [
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            },
            timeout=60
        )

        data = response.json()

        # DEBUG
        st.write("DEBUG:", data)

        if "choices" not in data:
            return f"API ERROR: {data}"

        return data["choices"][0]["message"]["content"]

    except Exception as e:
        return f"ERROR: {e}"


# =====================================
# BUTTON
# =====================================

if st.button("Run AI Analysis"):

    dso = calculate_dso(accounts_receivable, revenue)
    dio = calculate_dio(inventory, cogs)
    dpo = calculate_dpo(accounts_payable, cogs)

    ccc = calculate_ccc(dso, dio, dpo)

    st.subheader("📊 Results")

    st.write(f"DSO: {dso:.2f}")
    st.write(f"DIO: {dio:.2f}")
    st.write(f"DPO: {dpo:.2f}")
    st.write(f"CCC: {ccc:.2f}")

    st.subheader("🤖 AI Analysis")

    with st.spinner("Analyzing..."):

        result = ai_analysis(dso, dio, dpo, ccc)

        st.write(result)