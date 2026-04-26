# Week 15 Assignment: CV-Integrated Streamlit Deployment

**Student Name:** [Your Name]  
**Course:** Computer Vision  
**Date:** [Current Date]

## 1. Application Overview
The "PokePrice CV" application is a lightweight solution for identifying Pokemon cards and tracking their market value. By simulating a Computer Vision pipeline—including image upload, feature extraction, and database matching—the app demonstrates how vision-based tools can be delivered to end-users via a cloud-hosted web interface. It leverages the Pokemon TCG SDK to fetch real-world data based on analyzed features.

## 2. Streamlit Components Used
Below is a detailed explanation of the key Streamlit components utilized in the application (`app.py`):

*   **`st.set_page_config()`**: Configures the page title ("PokePrice Tracker CV") and sets the layout to "wide" to accommodate side-by-side comparison of user photos and registry images.
*   **`st.sidebar`**: Used to hold instructions and app metadata, keeping the main interface clean and focused on the data.
*   **`st.file_uploader()`**: The primary entry point for CV data. It allows users to submit images (JPG/PNG) of their physical cards for processing.
*   **`st.status()` / `st.spinner()`**: These components are used to communicate the "Vision Analysis" phase to the user. They provide visual feedback while the app "extracts features" and "matches patterns" against the dataset.
*   **`st.text_input()`**: Used for manual verification of the card identity, simulating a human-in-the-loop validation step common in CV applications.
*   **`st.columns()`**: Utilized to create a multi-pane layout: one for the upload/input and another for the analysis results.
*   **`st.image()`**: Displays both the user's uploaded photo and the official registry card image fetched from the API, allowing for visual confirmation of the match.
*   **`st.metric()`**: Displays the core output of the price tracker—Market Price, Low, and High values. It includes delta indicators to show market spreads.
*   **`st.balloons()`**: Triggered upon a successful match to provide dynamic user feedback.
*   **`st.error()` & `st.info()`**: Used for error handling (e.g., API connection issues) and instructional prompts.

## 3. Deployment Information

*   **Deployed Streamlit Application URL:** [INSERT YOUR STREAMLIT CLOUD URL HERE]
*   **GitHub Repository URL:** [INSERT YOUR GITHUB REPOSITORY URL HERE]

## 4. Screenshots
*(Insert screenshots showing: 1. Image upload, 2. Feature analysis status, 3. Successful price tracking result.)*
