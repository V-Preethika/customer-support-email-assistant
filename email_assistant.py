# -*- coding: utf-8 -*-
"""
Customer Support Email Assistant
Analyzes customer emails and generates classifications, summaries, and replies.
"""

import json
from datetime import datetime

# Mock responses for demonstration (when API is unavailable)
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
    import re
    match = re.search(r'(SHP\d+|ORD\d+)', email_text)
    return match.group(1) if match else None

def analyze_email(email_text):
    """
    Analyzes customer email and returns classification, summary, and reply.
    Uses mock data for demonstration.
    """
    tracking_id = extract_tracking_id(email_text)
    
    if tracking_id and tracking_id in MOCK_RESPONSES:
        response_data = MOCK_RESPONSES[tracking_id]
        return {
            "category": response_data["category"],
            "summary": response_data["summary"],
            "reply": response_data["reply"],
            "tracking_id": tracking_id,
            "source": "mock"
        }
    
    # Default response if no tracking ID found
    return {
        "category": "General Inquiry",
        "summary": "Customer inquiry regarding shipment or delivery.",
        "reply": """Dear Customer,

Thank you for contacting us. We appreciate your inquiry and will respond to your request shortly.

Please provide your shipment or order tracking ID for faster assistance.

Best regards,
Customer Support Team""",
        "tracking_id": None,
        "source": "default"
    }

def format_output(analysis):
    """Format the analysis results for display."""
    output = f"""
{'='*70}
CUSTOMER SUPPORT EMAIL ANALYSIS
{'='*70}

[CATEGORY]: {analysis['category']}

[SUMMARY]:
{analysis['summary']}

[REPLY]:
{analysis['reply']}

{'='*70}
"""
    return output

def save_analysis_to_file(analyses, filename="analysis_results.json"):
    """Save all analyses to a JSON file."""
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(analyses, f, indent=2, ensure_ascii=False)
    print(f"\n[OK] Analysis results saved to {filename}")

# Sample emails for testing
SAMPLE_EMAILS = [
    """Hi Team,
The shipment with tracking ID SHP458921 was supposed to arrive at our Bangalore warehouse yesterday, but the status still shows "In Transit". This shipment is required urgently for store replenishment. Could you please check the status and provide an updated delivery timeline?
Regards, Arun Mehta""",
    
    """Hello,
We received order ORD78324 today at our Hyderabad warehouse. Unfortunately, two cartons were damaged and several items inside appear to be broken. Please advise on the next steps for reporting the damage and requesting a replacement.
Thanks, Ritika Sharma
Warehouse Supervisor""",
    
    """Hi,
We received shipment SHP77431 today, but the invoice lists 5 cartons while only 4 cartons were delivered. Could you please investigate whether the remaining carton is still in transit?
Best regards, Vikram Singh
Inventory Team""",
    
    """Hi Support Team,
Could you please share the latest delivery ETA for shipment SHP99021? Our customer is asking for an update and we need to plan our warehouse operations accordingly.
Thanks, Rohit Jain
Supply Chain Coordinator""",
    
    """Hello,
We require the proof of delivery for shipment SHP66812 delivered last week to our Chennai warehouse. Please share the signed POD or delivery confirmation document at the earliest.
Regards, Anjali Nair
Logistics Team"""
]

if __name__ == "__main__":
    print("\n[AI] CUSTOMER SUPPORT EMAIL ASSISTANT\n")
    print(f"Processing {len(SAMPLE_EMAILS)} sample emails...\n")
    
    all_analyses = []
    
    # Process all sample emails
    for i, email in enumerate(SAMPLE_EMAILS, 1):
        print(f"\n{'#'*70}")
        print(f"EMAIL #{i}")
        print(f"{'#'*70}")
        print(f"\n[EMAIL]\n{email}\n")
        
        # Analyze the email
        analysis = analyze_email(email)
        all_analyses.append({
            "email_number": i,
            "original_email": email,
            "analysis": analysis
        })
        
        # Display formatted output
        print(format_output(analysis))
    
    # Save results to file
    save_analysis_to_file(all_analyses)
    
    print("\n" + "="*70)
    print("[OK] ANALYSIS COMPLETE")
    print("="*70)
    print(f"Processed: {len(SAMPLE_EMAILS)} emails")
    print(f"Results saved to: analysis_results.json")
