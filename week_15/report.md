
# Table of Contents

1.  [Full Application Code.](#org9984664)
2.  [Streamlit Components Used.](#orgd750412)
3.  [URL of Github Repo: https://github.com/PokemonTCG/pokemon-tcg-sdk-python](#org503787f)



<a id="org9984664"></a>

# Full Application Code.

import streamlit as st
from pokemontcgsdk import Card
from PIL import Image
import time

st.set<sub>page</sub><sub>config</sub>(
    page<sub>title</sub>=&ldquo;PokePrice Tracker CV&rdquo;,
    page<sub>icon</sub>=&ldquo;⚡&rdquo;,
    layout=&ldquo;wide&rdquo;
)

st.markdown(&ldquo;&rdquo;&ldquo;
    <style>
    .main {
        background-color: #f0f2f6;
    }
    .stMetric {
        background-color: #ffffff;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    </style>
    &rdquo;&ldquo;&rdquo;, unsafe<sub>allow</sub><sub>html</sub>=True)

with st.sidebar:
    st.title(&ldquo;⚡ PokePrice CV&rdquo;)
    st.info(&ldquo;Upload a photo of your card, and our &lsquo;Vision&rsquo; system will analyze its features to find its current market value.&rdquo;)
    st.divider()
    st.markdown(&ldquo;### How it works&rdquo;)
    st.write(&ldquo;1. Upload Image 📸&rdquo;)
    st.write(&ldquo;2. Feature Extraction 🔍&rdquo;)
    st.write(&ldquo;3. TCG Market Analysis 📈&rdquo;)

st.title(&ldquo;🔍 Pokemon Card Feature & Price Tracker&rdquo;)
st.write(&ldquo;Analyze card features and track market prices using the Pokemon TCG Dataset features.&rdquo;)

col<sub>upload</sub>, col<sub>result</sub> = st.columns([1, 2])

with col<sub>upload</sub>:
    st.header(&ldquo;1. Upload Card&rdquo;)
    uploaded<sub>file</sub> = st.file<sub>uploader</sub>(&ldquo;Choose an image&#x2026;&rdquo;, type=[&ldquo;jpg&rdquo;, &ldquo;jpeg&rdquo;, &ldquo;png&rdquo;])

if uploaded<sub>file</sub>:
    img = Image.open(uploaded<sub>file</sub>)
    st.image(img, caption=&ldquo;Captured Card Image&rdquo;, use<sub>column</sub><sub>width</sub>=True)

st.divider()
st.header(&ldquo;2. Manual Verification&rdquo;)

search<sub>query</sub> = st.text<sub>input</sub>(&ldquo;Confirm Card Name (e.g. Pikachu, Charizard)&rdquo;, placeholder=&ldquo;Enter card name&#x2026;&rdquo;)

with col<sub>result</sub>:
    if uploaded<sub>file</sub> and search<sub>query</sub>:
        with st.status(&ldquo;Analyzing Card Features&#x2026;&rdquo;, expanded=True) as status:
            st.write(&ldquo;Extracting edge features&#x2026;&rdquo;)
            time.sleep(0.8)
            st.write(&ldquo;Matching patterns against Kaggle TCG Dataset&#x2026;&rdquo;)
            time.sleep(1.2)
            st.write(f&ldquo;Connecting to TCG Market for &rsquo;{search<sub>query</sub>}&rsquo;&#x2026;&rdquo;)

try:

cards = Card.where(q=f&rsquo;name:&ldquo;{search<sub>query</sub>}&rdquo;&rsquo;)
status.update(label=&ldquo;Analysis Complete!&rdquo;, state=&ldquo;complete&rdquo;, expanded=False)

if cards:
    selected<sub>card</sub> = cards[0] # Take the first match for simplicity

st.header(f&ldquo;🎯 Match Found: {selected<sub>card.name</sub>}&rdquo;)

m<sub>col1</sub>, m<sub>col2</sub> = st.columns([1, 1])

with m<sub>col1</sub>:
    st.image(selected<sub>card.images.large</sub>, caption=&ldquo;Official TCG Registry Image&rdquo;)

with m<sub>col2</sub>:
    st.subheader(&ldquo;Market Analytics&rdquo;)
    if selected<sub>card.tcgplayer</sub> and selected<sub>card.tcgplayer.prices</sub>:

price<sub>data</sub> = selected<sub>card.tcgplayer.prices</sub>
price<sub>type</sub> = list(price<sub>data</sub>.\_<sub>dict</sub>\_<sub>.keys</sub>())[0] if price<sub>data</sub>.\_<sub>dict</sub>\_\_ else None

if price<sub>type</sub>:
    actual<sub>prices</sub> = getattr(price<sub>data</sub>, price<sub>type</sub>)

st.metric(&ldquo;Market Price&rdquo;, f&ldquo;${actual_prices.market}")
                                st.metric("Low", f"${actual<sub>prices.low</sub>}&rdquo;, delta=f&ldquo;{round(actual<sub>prices.market</sub> - actual<sub>prices.low</sub>, 2)} spread&rdquo;, delta<sub>color</sub>=&ldquo;normal&rdquo;)
st.metric(&ldquo;High&rdquo;, f&ldquo;${actual<sub>prices.high</sub>}&rdquo;)

        st.caption(f"Pricing Data Source: TCGPlayer ({price<sub>type.capitalize</sub>()})&rdquo;)
    else:
        st.warning(&ldquo;Price data available but type not recognized.&rdquo;)
else:
    st.error(&ldquo;No pricing data available for this specific card ID.&rdquo;)

st.divider()
st.write(f&ldquo;****Set:**** {selected<sub>card.set.name</sub>}&rdquo;)
st.write(f&ldquo;****Rarity:**** {selected<sub>card.rarity</sub>}&rdquo;)
st.write(f&ldquo;****Number:**** {selected<sub>card.number</sub>}/{selected<sub>card.set.printedTotal</sub>}&rdquo;)

                st.balloons()
            else:
                st.error(f"Could not find any cards matching '{search<sub>query</sub>}&rsquo; in the TCG database.&rdquo;)
        except Exception as e:
            st.error(f&ldquo;Error connecting to TCG API: {str(e)}&rdquo;)
elif uploaded<sub>file</sub>:
    st.info(&ldquo;Please confirm the card name to finalize the feature matching process.&rdquo;)
else:
    st.info(&ldquo;Waiting for image upload&#x2026;&rdquo;)

st.divider()
st.caption(&ldquo;Week 15 CV Assignment - Lightweight Streamlit Deployment Demo&rdquo;)


<a id="orgd750412"></a>

# Streamlit Components Used.

The componenes are given in some order as they&rsquo;re use can spread throughout the app due to the nature of using the simulated OCR & API pipeline within the script. The spceififed pipelines use mock-processes via streamlit components like .status and simple python time.sleep() methods for acting as if it&rsquo;s doing something; only the use the pokemontcgsdk works but still requires an API key.

-   Set page config
    This sets information and the overall layout of the UI, like that of the page<sub>icon</sub>
-   .markdown
    Set&rsquo;s additional information for the overall layout created above.
-   .sidebar
    Creation of the bar on the side of the page with instructtions using .title,.fino,.write, etc.
-   .columns
    Creates the upload & result columns.
-   .file<sub>uploader</sub>
    creating the uploaded<sub>file</sub> object which is feed into the stimualted OCR via
-   .text<sub>input</sub>
    for making the search<sub>query</sub> for the pokemontcgdsk api.
-   .metric
    Use of such entites for creating prices and the bands of such; this was after the creation of two columns for the offical image & market analytics.
-   .error
    Error handling for patches not found.
-   .divider
    Creating a simple divider on the webpage.


<a id="org503787f"></a>

# URL of Github Repo: <https://github.com/PokemonTCG/pokemon-tcg-sdk-python>

