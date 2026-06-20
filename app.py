import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="Claim Automation Tool",
    page_icon="🏥"
)

st.title("🏥 Claim Reason Code Automation Tool")

st.markdown("### Enter Dates in MM/DD/YYYY Format")

# Inputs
auth_date_str = st.text_input("Auth Date", placeholder="MM/DD/YYYY")
claim_date_str = st.text_input("Oriental Claim Process Date", placeholder="MM/DD/YYYY")

status = st.radio(
    "Is the claim Paying or Denying?",
    ["Paying", "Denying"]
)

processed_by = st.radio(
    "Original Claim Processed by:",
    ["System", "Associate"]
)

if st.button("Check Reason Code"):

    try:
        auth_date = datetime.strptime(auth_date_str, "%m/%d/%Y")
        claim_date = datetime.strptime(claim_date_str, "%m/%d/%Y")

        st.write(f"Auth Date: {auth_date.strftime('%m/%d/%Y')}")
        st.write(f"Claim Date: {claim_date.strftime('%m/%d/%Y')}")

        # Determine claim type
        if auth_date >= claim_date:
            claim_type = "Post Auth"
        else:
            claim_type = "Pre Auth"

        st.success(f"Claim Type: {claim_type}")

        # -----------------------------
        # NEW OVERRIDE RULE (IMPORTANT)
        # -----------------------------
        if claim_type == "Pre Auth" and processed_by == "System":

            if status == "Paying":
                reason_code = "S33"
                st.success("Claim Status: Paying")
            else:
                reason_code = "X33"
                st.error("Claim Status: Denying")

        else:
            # Existing logic (unchanged)

            if status == "Paying":

                if claim_type == "Pre Auth":
                    reason_code = "S1O"
                else:
                    reason_code = "S50"

                st.success("Claim Status: Paying")

            else:  # Denying

                if claim_type == "Pre Auth":
                    reason_code = "X1O"
                else:
                    reason_code = "X10"

                st.error("Claim Status: Denying")

        st.success(f"Final Reason Code: {reason_code}")

        st.info(f"Processed By: {processed_by}")

    except ValueError:
        st.error("Please enter dates in MM/DD/YYYY format.\nExample: 06/21/2026")