# ⚡ PokePrice CV: Lightweight TCG Price Tracker ✨

This project is a Streamlit-based application designed to bridge the gap between computer vision analysis and real-world TCG (Trading Card Game) markets. It simulates a CV workflow where card features are analyzed from an uploaded image and matched against the Pokemon TCG database to provide real-time market pricing.

## 🚀 Features
- **📸 Image Upload & Processing:** Accepts photos of physical cards and displays them for analysis.
- **🔍 Simulated Feature Analysis:** Demonstrates a CV pipeline step (Edge detection/Pattern matching) with real-time feedback.
- **📈 Real-time Market Data:** Integrates with the [Pokemon TCG API](https://pokemontcg.io/) to fetch live market prices via TCGPlayer.
- **🎯 Dynamic Metrics:** Displays Market, High, and Low prices using Streamlit's metric components.
- **🖼️ Side-by-Side Comparison:** Compares the user's photo with the official high-resolution registry image.

## 💻 Running Locally 🚀

1. Ensure you have Python installed.
2. Clone this repository.
3. Navigate to the project directory.
4. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Run the Streamlit app:
   ```bash
   streamlit run app.py
   ```
6. The application should open automatically in your browser.

## 🌐 Deployment ☁️
This application is optimized for **Streamlit Community Cloud**:
1. Push this project to GitHub.
2. Deploy via the Streamlit dashboard.
3. No external database or heavy model files are required, making deployment extremely fast.

---
*Created for Week 15 CV Assignment.*
