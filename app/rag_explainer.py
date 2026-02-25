import google.generativeai as genai

genai.configure(api_key="YOUR_KEY")

model = genai.GenerativeModel("gemini-pro")

def explain(alert_text):
    response = model.generate_content(
        f"Explain sustainability impact of this anomaly: {alert_text}"
    )
    return response.text