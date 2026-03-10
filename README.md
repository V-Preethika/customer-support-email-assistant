# 🤖 Customer Support Email Assistant

An AI-powered assistant that automatically processes customer support emails by classifying issues, summarizing content, and generating professional replies.

## Features

✅ **Issue Classification** - Automatically categorizes emails into:
- Shipment Delay
- Damaged Items
- Missing Carton
- Delivery ETA Request
- Proof of Delivery Request
- Other

✅ **Email Summarization** - Generates concise 1-2 sentence summaries

✅ **Automated Replies** - Creates polite, professional support responses

✅ **Web Interface** - User-friendly Streamlit UI for easy interaction

## Tech Stack

- **Python 3.8+**
- **Google Gemini API** - LLM for analysis
- **Streamlit** - Web interface
- **google-generativeai** - Gemini SDK

## Installation

1. Clone the repository:
```bash
git clone <repo-url>
cd customer-support-assistant
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. The API key is already configured in the code.

## Usage

### Option 1: Command Line (Simple Script)

Run the basic Python script to analyze all sample emails:

```bash
python email_assistant.py
```

This will process 5 sample emails and display:
- Original email
- Classified issue category
- Email summary
- Suggested reply

### Option 2: Web Interface (Streamlit App)

Launch the interactive web app:

```bash
streamlit run app.py
```

Then:
1. Open your browser to `http://localhost:8501`
2. Paste a customer email or select a sample
3. Click "Analyze Email"
4. View classification, summary, and reply
5. Download the reply as a text file

## Sample Output

**Input Email:**
```
Hi Team,
The shipment with tracking ID SHP458921 was supposed to arrive at our 
Bangalore warehouse yesterday, but the status still shows "In Transit". 
This shipment is required urgently for store replenishment. Could you 
please check the status and provide an updated delivery timeline?
Regards, Arun Mehta
```

**Output:**
```
CATEGORY: Shipment Delay

SUMMARY: Customer reports that shipment SHP458921 has not arrived and 
still shows "In Transit" status, requiring urgent delivery.

REPLY: Dear Arun,

Thank you for contacting us. We understand the urgency of your shipment. 
Our logistics team is currently investigating the status of shipment 
SHP458921 and will provide you with an updated delivery timeline shortly.

We appreciate your patience and will keep you informed.

Best regards,
Customer Support Team
```

## Project Structure

```
.
├── email_assistant.py      # Main CLI script
├── app.py                  # Streamlit web app
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## How It Works

1. **Input**: Customer email text
2. **Processing**: Sends email to Gemini API with structured prompt
3. **Analysis**: 
   - Classifies issue type
   - Generates summary
   - Creates professional reply
4. **Output**: Formatted results with all three components

## API Configuration

The Google Gemini API key is pre-configured. If you need to update it:

Edit the `API_KEY` variable in both `email_assistant.py` and `app.py`:

```python
API_KEY = "your-api-key-here"
```

## Performance

- **Processing Time**: ~2-3 seconds per email
- **Accuracy**: High classification accuracy for logistics/shipping emails
- **Scalability**: Can process multiple emails sequentially

## Future Enhancements

- Batch email processing
- Custom issue categories
- Email template customization
- Integration with email systems (Gmail, Outlook)
- Multi-language support
- Sentiment analysis
- Customer satisfaction tracking

## License

MIT License

## Support

For issues or questions, please create an issue in the repository.
