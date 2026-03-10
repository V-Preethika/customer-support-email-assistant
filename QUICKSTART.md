# Quick Start Guide

## Installation

1. **Install Python dependencies:**
```bash
python -m pip install -r requirements.txt
```

## Running the Application

### Option 1: Command Line (Recommended for Testing)

Process all 5 sample emails and save results to JSON:

```bash
python email_assistant.py
```

**Output:**
- Console display with formatted analysis for each email
- `analysis_results.json` file with complete results

### Option 2: Web Interface (Streamlit)

Launch the interactive web app:

```bash
streamlit run app.py
```

Then:
1. Open browser to `http://localhost:8501`
2. Paste an email or select a sample
3. Click "Analyze Email"
4. View results and download reply

---

## Features

### 1. Issue Classification
Automatically categorizes emails into:
- Shipment Delay
- Damaged Items
- Missing Carton
- Delivery ETA Request
- Proof of Delivery Request
- General Inquiry

### 2. Email Summarization
Generates concise 1-2 sentence summaries of customer issues

### 3. Automated Reply Generation
Creates professional, empathetic support responses

### 4. Tracking ID Extraction
Automatically identifies shipment/order numbers (SHP*, ORD*)

---

## File Structure

```
.
├── email_assistant.py      # Main CLI script
├── app.py                  # Streamlit web app
├── requirements.txt        # Python dependencies
├── README.md              # Full documentation
├── QUICKSTART.md          # This file
├── SAMPLE_OUTPUT.md       # Example outputs
└── analysis_results.json  # Generated results (after running)
```

---

## Example Usage

### CLI Example
```bash
$ python email_assistant.py

🤖 CUSTOMER SUPPORT EMAIL ASSISTANT

Processing 5 sample emails...

######################################################################
EMAIL #1
######################################################################

📧 ORIGINAL EMAIL:
Hi Team,
The shipment with tracking ID SHP458921 was supposed to arrive...

======================================================================
CUSTOMER SUPPORT EMAIL ANALYSIS
======================================================================

📋 ISSUE CATEGORY: Shipment Delay

📝 SUMMARY:
Customer reports that shipment SHP458921 has not arrived...

💬 SUGGESTED REPLY:
Dear Arun,

Thank you for contacting us...

======================================================================

✅ Analysis results saved to analysis_results.json
```

### Web App Example
1. Open Streamlit app
2. Paste email or select "Shipment Delay" sample
3. Click "Analyze Email"
4. View results in formatted sections
5. Download reply as text file

---

## Customization

### Adding New Sample Emails

Edit `email_assistant.py` or `app.py` and add to `SAMPLE_EMAILS` or `samples` dict:

```python
SAMPLE_EMAILS = [
    """Your email text here...""",
    # Add more emails
]
```

### Adding New Issue Categories

Update the classification prompt in `analyze_email()` function:

```python
prompt = f"""...
1. Classify the issue into one of these categories:
   - Your New Category
   - Another Category
...
"""
```

### Modifying Reply Templates

Edit the `MOCK_RESPONSES` dictionary to customize replies for specific tracking IDs.

---

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'streamlit'"
**Solution:** Run `python -m pip install -r requirements.txt`

### Issue: Streamlit app won't start
**Solution:** Try `python -m streamlit run app.py`

### Issue: No output from CLI script
**Solution:** Check that you're in the correct directory and Python is installed

---

## Next Steps

1. **Test with CLI:** Run `python email_assistant.py` to see sample outputs
2. **Try Web App:** Run `streamlit run app.py` for interactive testing
3. **Integrate with API:** Replace mock responses with actual Gemini API calls
4. **Customize:** Modify templates and categories for your use case
5. **Deploy:** Host the Streamlit app on Streamlit Cloud or your server

---

## Support

For issues or questions:
1. Check the README.md for detailed documentation
2. Review SAMPLE_OUTPUT.md for example results
3. Verify all dependencies are installed: `pip list | grep -E "streamlit|google"`

---

## License

MIT License - Feel free to use and modify for your needs.
