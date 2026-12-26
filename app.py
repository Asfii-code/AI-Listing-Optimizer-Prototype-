
import streamlit as st
import os
from dotenv import load_dotenv
from google import genai

# Load backend API key
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

# Initialize Gemini client
client = genai.Client(api_key=API_KEY) if API_KEY else None

# Streamlit configuration
st.set_page_config(
    page_title="AI Listing Optimizer",
    page_icon="🚀",
    layout="centered"
)

st.title("🚀 AI Listing Optimizer")
st.write("Create SEO-friendly product listings in seconds.")

# Product information
product = st.text_input(
    "Product Name",
    placeholder="Example: Stainless Steel Oil Sprayer"
)

features = st.text_area(
    "Product Features",
    placeholder="Capacity, material, uses, benefits..."
)

platform = st.selectbox(
    "Select Marketplace",
    ["eBay", "Shopify", "Amazon"]
)

# Generate listing
if st.button("Generate Listing"):

    if not product.strip() or not features.strip():
        st.warning("Please fill in all fields.")

    elif not client:
        st.error("Gemini API key is missing. Check your .env file.")

    else:
        prompt = f"""
        You are an expert ecommerce SEO specialist.

        Create an optimized ecommerce product listing.

        Product: {product}
        Features: {features}
        Marketplace: {platform}

        Generate:

        1. SEO-friendly product title.
        2. Professional product description.
        3. Five product benefits.
        4. Relevant search keywords.
        5. Five bullet points for the listing.

        Instructions:
        - Optimize for the selected marketplace.
        - Use professional ecommerce language.
        - Do not invent product specifications.
        - Only use information provided by the user.
        """

        try:
            with st.spinner("Gemini is generating your listing..."):

                response = client.models.generate_content(
                    model="gemini-3.8-flash",
                    contents=prompt
                )

            if response.text:
                st.success("Listing generated successfully!")

                st.subheader("Your Optimized Listing")
                st.markdown(response.text)

                st.download_button(
                    label="Download Listing",
                    data=response.text,
                    file_name="optimized_listing.txt",
                    mime="text/plain"
                )
            else:
                st.warning("The AI returned an empty response.")

        except Exception as e:
            st.error(f"Gemini API Error: {e}")
