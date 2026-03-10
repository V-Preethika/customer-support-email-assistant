# Gemini API Setup Guide

## Current Status

The application currently uses **mock data** for demonstration purposes. This allows you to test the full functionality without API quota issues.

## Switching to Live Gemini API

When you have API quota available, follow these steps:

### Step 1: Verify Your API Key

Your API key is already configured in the code:
```python
API_KEY = "AIzaSyBXvbq1JNsfGLEu3U1UBrNuf9QywYDXxuc"
```

### Step 2: Check Available Models

To see which models are available for your API key:

```bash
python -c "import google.genai as genai; client = genai.Client(api_key='YOUR_KEY'); print([m.name for m in client.models.list()])"
```

### Step 3: Update Model Name

Edit `email_assistant.py` and `app.py`, find the `analyze_email()` function:

```python
# Current (mock data):
# No API call

# To use live API, uncomment and update:
response = client.models.generate_content(
    model="gemini-1.5-flash",  # or another available model
    contents=prompt
)
```

### Step 4: Replace Mock Implementation

In `email_assistant.py`, replace the mock-based `analyze_email()` function:

```python
def analyze_email(email_text):
    """Analyzes customer email using live Gemini API."""
    
    prompt = f"""You are a professional customer support assistant. Analyze the following customer email and perform these tasks:

1. Classify the issue into one of these categories:
   - Shipment Delay
   - Damaged Items
   - Missing Carton
   - Delivery ETA Request
   - Proof of Delivery Request
   - Other

2. Summarize the email in 1-2 sentences

3. Generate a polite, professional support reply

Email:
{email_text}

Return your response in this exact format:
CATEGORY: [issue category]
SUMMARY: [email summary]
REPLY: [professional reply]"""

    response = client.models.generate_content(
        model="gemini-1.5-flash",
        contents=prompt
    )
    
    result_text = response.text
    
    # Extract sections
    category = extract_section(result_text, "CATEGORY:")
    summary = extract_section(result_text, "SUMMARY:")
    reply = extract_section(result_text, "REPLY:")
    
    return {
        "category": category,
        "summary": summary,
        "reply": reply
    }
```

## Available Models

### Recommended Models (by performance/cost)

| Model | Speed | Cost | Best For |
|-------|-------|------|----------|
| gemini-1.5-flash | Very Fast | Low | Quick responses, high volume |
| gemini-1.5-pro | Fast | Medium | Balanced performance |
| gemini-2.0-flash | Fastest | Low | Real-time applications |

### Checking Quota

Visit: https://ai.google.dev/rate-limit

### Free Tier Limits

- **Requests per minute:** 15 (free tier)
- **Requests per day:** 1,500 (free tier)
- **Input tokens per minute:** 1,000,000 (free tier)

## Troubleshooting API Issues

### Error: "429 RESOURCE_EXHAUSTED"
- **Cause:** API quota exceeded
- **Solution:** Wait for quota reset or upgrade to paid plan

### Error: "404 NOT_FOUND"
- **Cause:** Model name is incorrect or not available
- **Solution:** Check available models using the command above

### Error: "401 UNAUTHENTICATED"
- **Cause:** Invalid API key
- **Solution:** Verify API key in code

## Upgrading to Paid Plan

1. Go to [Google AI Studio](https://ai.google.dev)
2. Click "Get API Key"
3. Create a new project or select existing
4. Enable billing
5. Copy your new API key
6. Update the `API_KEY` variable in the code

## Environment Variables (Optional)

Instead of hardcoding the API key, use environment variables:

```python
import os
API_KEY = os.getenv("GEMINI_API_KEY")
```

Then set the environment variable:

**Windows (PowerShell):**
```powershell
$env:GEMINI_API_KEY = "your-api-key-here"
```

**Windows (CMD):**
```cmd
set GEMINI_API_KEY=your-api-key-here
```

**Linux/Mac:**
```bash
export GEMINI_API_KEY="your-api-key-here"
```

## Performance Optimization

### Batch Processing

For processing multiple emails efficiently:

```python
def batch_analyze_emails(emails, batch_size=5):
    """Process multiple emails with rate limiting."""
    import time
    results = []
    
    for i, email in enumerate(emails):
        result = analyze_email(email)
        results.append(result)
        
        # Rate limiting: wait between requests
        if (i + 1) % batch_size == 0:
            time.sleep(1)  # Wait 1 second between batches
    
    return results
```

### Caching Responses

To avoid re-analyzing the same emails:

```python
import json
from functools import lru_cache

@lru_cache(maxsize=100)
def analyze_email_cached(email_text):
    """Cached version of analyze_email."""
    return analyze_email(email_text)
```

## Cost Estimation

### Free Tier
- **Cost:** $0
- **Monthly capacity:** ~1,500 emails (at 15 req/min)

### Paid Tier (Pay-as-you-go)
- **Input tokens:** $0.075 per 1M tokens
- **Output tokens:** $0.30 per 1M tokens
- **Estimated cost per email:** $0.001 - $0.005

## Support

- [Gemini API Documentation](https://ai.google.dev/docs)
- [Rate Limits Guide](https://ai.google.dev/gemini-api/docs/rate-limits)
- [Troubleshooting](https://ai.google.dev/docs/troubleshooting)

## Next Steps

1. Verify your API key works
2. Check available models
3. Update the code with your preferred model
4. Test with a single email first
5. Monitor usage on the rate limit dashboard
6. Scale up as needed
