import streamlit as st
import re

# Mock responses for demonstration
MOCK_RESPONSES = {
    "SHP458921": {
        "category": "Shipment Delay",
        "summary": "Customer reports that shipment SHP458921 has not arrived at Bangalore warehouse and still shows 'In Transit' status, requiring urgent delivery.",
        "reply": """Dear Arun,

Thank you for contacting us. We understand the urgency of your shipment. Our logistics team is currently investigating the status of shipment SHP458921 and will provide you with an updated delivery timeline within 24 hours.

We appreciate your patience and will keep you informed.

Best regards,
Customer Support Team"""
    },
    "ORD78324": {
        "category": "Damaged Items",
        "summary": "Customer received order ORD78324 with two damaged cartons and broken items inside, requesting guidance on damage reporting and replacement.",
        "reply": """Dear Ritika,

Thank you for reporting this issue. We sincerely apologize for the damaged items in your shipment. Our team will immediately initiate a damage claim and arrange for replacement items to be sent to your Hyderabad warehouse.

Please reply with photos of the damaged cartons for our records. We will prioritize this replacement shipment.

Best regards,
Customer Support Team"""
    },
    "SHP77431": {
        "category": "Missing Carton",
        "summary": "Customer reports one carton missing in shipment SHP77431 - invoice lists 5 cartons but only 4 were delivered.",
        "reply": """Dear Vikram,

Thank you for bringing this to our attention. We will immediately investigate the missing carton from shipment SHP77431. Our logistics team will verify the shipment details and track the remaining carton.

We will update you within 48 hours with the status and expected delivery date for the missing carton.

Best regards,
Customer Support Team"""
    },
    "SHP99021": {
        "category": "Delivery ETA Request",
        "summary": "Customer requests the latest delivery ETA for shipment SHP99021 to plan warehouse operations.",
        "reply": """Dear Rohit,

Thank you for your inquiry. We are currently tracking shipment SHP99021 and will provide you with the latest delivery ETA within 2 hours.

Please check your email for the updated tracking information and delivery timeline.

Best regards,
Customer Support Team"""
    },
    "SHP66812": {
        "category": "Proof of Delivery Request",
        "summary": "Customer requests proof of delivery document for shipment SHP66812 delivered to Chennai warehouse last week.",
        "reply": """Dear Anjali,

Thank you for your request. We will retrieve the signed proof of delivery (POD) for shipment SHP66812 and send it to you via email within 24 hours.

If you need any additional documentation, please let us know.

Best regards,
Customer Support Team"""
    }
}

def extract_tracking_id(email_text):
    """Extract tracking ID from email."""
    match = re.search(r'(SHP\d+|ORD\d+)', email_text)
    return match.group(1) if match else None

def analyze_email(email_text):
    """Analyzes customer email using mock data."""
    tracking_id = extract_tracking_id(email_text)
    
    if tracking_id and tracking_id in MOCK_RESPONSES:
        response_data = MOCK_RESPONSES[tracking_id]
        return {
            "category": response_data["category"],
            "summary": response_data["summary"],
            "reply": response_data["reply"]
        }
    
    return {
        "category": "General Inquiry",
        "summary": "Customer inquiry regarding shipment or delivery.",
        "reply": """Dear Customer,

Thank you for contacting us. We appreciate your inquiry and will respond to your request shortly.

Please provide your shipment or order tracking ID for faster assistance.

Best regards,
Customer Support Team"""
    }

# Streamlit UI
st.set_page_config(page_title="Support Email Assistant", layout="wide")
st.title("🤖 Customer Support Email Assistant")
st.markdown("Analyze customer emails instantly - Classify issues, summarize, and generate replies")

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📧 Input Email")
    email_input = st.text_area("Paste customer email here:", height=250, placeholder="Enter email text...")

with col2:
    st.subheader("📋 Sample Emails")
    sample_choice = st.selectbox(
        "Or select a sample email:",
        ["None", "Shipment Delay", "Damaged Items", "Missing Carton", "Delivery ETA", "POD Request"]
    )

samples = {
    "Shipment Delay": "Hi Team, The shipment with tracking ID SHP458921 was supposed to arrive at our Bangalore warehouse yesterday, but the status still shows 'In Transit'. This shipment is required urgently for store replenishment. Could you please check the status and provide an updated delivery timeline? Regards, Arun Mehta",
    "Damaged Items": "Hello, We received order ORD78324 today at our Hyderabad warehouse. Unfortunately, two cartons were damaged and several items inside appear to be broken. Please advise on the next steps for reporting the damage and requesting a replacement. Thanks, Ritika Sharma",
    "Missing Carton": "Hi, We received shipment SHP77431 today, but the invoice lists 5 cartons while only 4 cartons were delivered. Could you please investigate whether the remaining carton is still in transit? Best regards, Vikram Singh",
    "Delivery ETA": "Hi Support Team, Could you please share the latest delivery ETA for shipment SHP99021? Our customer is asking for an update and we need to plan our warehouse operations accordingly. Thanks, Rohit Jain",
    "POD Request": "Hello, We require the proof of delivery for shipment SHP66812 delivered last week to our Chennai warehouse. Please share the signed POD or delivery confirmation document at the earliest. Regards, Anjali Nair"
}

if sample_choice != "None":
    email_input = samples[sample_choice]

if st.button("🔍 Analyze Email", type="primary", use_container_width=True):
    if email_input.strip():
        with st.spinner("Analyzing email..."):
            analysis = analyze_email(email_input)
        
        st.success("Analysis Complete!")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Issue Category", analysis["category"])
        
        st.divider()
        st.subheader("📝 Summary")
        st.write(analysis["summary"])
        
        st.divider()
        st.subheader("💬 Suggested Reply")
        st.write(analysis["reply"])
        
        st.divider()
        st.download_button(
            label="📥 Download Reply",
            data=analysis["reply"],
            file_name="support_reply.txt",
            mime="text/plain"
        )
    else:
        st.warning("Please enter an email or select a sample email.")
