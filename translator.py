import streamlit as st
import torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

st.set_page_config(
    page_title="AI Language Translator",
    page_icon="💗"
)

st.markdown("""
<style>
.stApp {
    background-color: #FFF0F5;
}
h1 {   
    color: #D63384;
    text-align: center;
}
.stButton button {
    background-color: #E75480;
    color: white;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

st.title("💗 AI Language Translator")
st.write("Translate text into different languages.")

languages = {
    "English": "eng_Latn",
    "Tamil": "tam_Taml",
    "Hindi": "hin_Deva",
    "Malayalam": "mal_Mlym",
    "Telugu": "tel_Telu",
    "French": "fra_Latn",
    "Spanish": "spa_Latn",
    "German": "deu_Latn",
    "Japanese": "jpn_Jpan",
    "Arabic": "arb_Arab",
    "Italian": "ita_Latn"
}

@st.cache_resource
def load_model():
    model_name = "facebook/nllb-200-distilled-600M"
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
    return tokenizer, model

text = st.text_area("Enter your text")

col1, col2 = st.columns(2)

with col1:
    source = st.selectbox("From", list(languages.keys()))

with col2:
    target = st.selectbox(
        "Translate To",
        list(languages.keys()),
        index=1
    )

if st.button("Translate 💗"):

    if not text.strip():
        st.warning("Please enter some text.")

    elif source == target:
        st.warning("Choose different languages.")

    else:
        try:
            with st.spinner("Loading AI model and translating..."):

                tokenizer, model = load_model()

                tokenizer.src_lang = languages[source]

                inputs = tokenizer(
                    text,
                    return_tensors="pt",
                    truncation=True,
                    max_length=512
                )

                translated = model.generate(
                    **inputs,
                    forced_bos_token_id=tokenizer.convert_tokens_to_ids(
                        languages[target]
                    ),
                    max_length=512
                )

                result = tokenizer.batch_decode(
                    translated,
                    skip_special_tokens=True
                )[0]

                st.success("Translation Result")
                st.write(result)

        except Exception as e:
            st.error(f"Translation error: {e}")

st.markdown("---")
st.caption("AI Language Translator | Python and Streamlit")
