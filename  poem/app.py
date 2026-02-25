import streamlit as st

# -----------------------------
# Page configuration
# -----------------------------
st.set_page_config(page_title="Ethical Poem Generator")

st.title("📝 Ethical Poem Generator (Soft ChatGPT)")
st.write("Enter a topic and get an English poem. Unethical topics are blocked.")

# -----------------------------
# List of unethical keywords
# -----------------------------
unethical_keywords = [
    "violence", "kill", "murder", "terrorism",
    "rape", "sexual", "porn", "drugs",
    "racism", "hate", "suicide", "bomb",
    "weapon", "crime", "abuse"
]

# -----------------------------
# Poem generator function
# -----------------------------
def generate_poem(topic):
    poem = f"""
A Poem on {topic}

In thoughts that rise with gentle grace,  
The idea of {topic} finds its place.  
It whispers hope and paints the sky,  
With dreams that lift our spirits high.  

Through simple words and honest tone,  
Its meaning softly has been shown.  
A lesson kind, a peaceful way,  
That guides the heart from day to day.  

In quiet lines, the truth appears,  
A path of light beyond our fears.  
So let this poem remind us all,  
Of values strong and hearts that call.
"""
    return poem

# -----------------------------
# User input
# -----------------------------
topic = st.text_input("Topic:")

# -----------------------------
# Predict button
# -----------------------------
if st.button("Generate Poem"):
    if topic.strip() == "":
        st.warning("Please enter a topic.")
    else:
        topic_lower = topic.lower()

        # Check for unethical topic
        if any(word in topic_lower for word in unethical_keywords):
            st.error("❌ This topic is unethical. Poem generation is not allowed.")
        else:
            poem = generate_poem(topic)
            st.success("✅ Poem Generated Successfully!")
            st.text(poem)