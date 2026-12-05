
import streamlit as st
from google import genai

def explain_fault(fault, voltage, current, temperature, load):

    if fault == "NORMAL":
        return "No fault detected."

    try:
        client = genai.Client(
            api_key=st.secrets["GEMINI_API_KEY"]
        )

        prompt = f"""
        You are an educational transformer monitoring assistant.

        Explain these simulated readings:
        Fault: {fault}
        Voltage: {voltage} V
        Current: {current} A
        Temperature: {temperature} C
        Load: {load} kVA

        Give:
        1. Fault explanation
        2. Possible causes
        3. Recommended checks
        4. Prevention suggestions

        Use simple English and clear headings.
        This is only a software simulation.
        """

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        return response.text

    except Exception as e:
        return f"Gemini connection error: {e}"
