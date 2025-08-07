
import streamlit as st

def show_imputation():
    st.header("🧩 Data Imputation Techniques")
    st.markdown("""
    - **Mean/Median/Mode Imputation**
    - **KNN Imputation**
    - **MICE (Multiple Imputation by Chained Equations)**
    - **Regression Imputation**
    - **Interpolation**
    - **Indicator for Missingness**
    """)
def show_categorical_weight():
    st.header("⚖️ Dropped Category Weight in Categorical Variables")
    st.markdown("""
    - When a category is dropped (e.g., in one-hot encoding), its effect is absorbed into the intercept or reference group.
    - The model interprets all coefficients relative to the dropped category.
    """)
def show_initializers():
    st.header("🔬 Initializers in ML")
    st.markdown("""
    - **Zeros/Ones**: All weights start at 0 or 1
    - **Random Uniform/Normal**: Random values
    - **Xavier/Glorot**: Good for tanh/sigmoid
    - **He**: Good for ReLU
    - **Lecun**: Good for SELU
    - **Blog**: Use-case driven selection, see [Keras docs](https://keras.io/api/layers/initializers/)
    """)
def show_llm():
    st.header("🧠 LLM Model Structure & API")
    st.markdown("""
    - **API Example**: OpenAI, HuggingFace, Groq
    - **Structure**: Layers (embedding, transformer blocks, output), neurons, activation functions
    - **Try your own**: Use HuggingFace Transformers, train a small GPT-2
    """)
def show_optimizers():
    st.header("⚡ Optimizers in ML")
    st.markdown("""
    - **SGD**: Simple, baseline
    - **Momentum**: Adds velocity
    - **Adam**: Adaptive, most popular
    - **RMSprop, Adagrad, Adadelta**: Adaptive learning rates
    - **Blog**: Choose based on convergence, speed, memory
    """)
def show_activation_pooling():
    st.header("🔗 Activation Functions & Pooling")
    st.markdown("""
    - **ReLU**: Max pooling
    - **Sigmoid/Tanh**: Average pooling
    - **Softmax**: Global pooling
    - **Blog**: Match activation to pooling for best results
    """)
def run():
    st.title("🤖 ML Mini Dashboard")
    st.markdown("Welcome to the Machine Learning Dashboard!")
    
    # Display available ML modules
    st.subheader("📊 Available ML Modules")
    
    ml_modules = [
        {
            "name": "📈 ML Regression",
            "description": "Advanced regression analysis with data visualization and machine learning models",
            "status": "✅ Available"
        }
    ]
    
    for module in ml_modules:
        with st.expander(f"{module['name']} - {module['status']}"):
            st.write(module['description'])
            st.info("Select this module from the sidebar to access it directly.")
    
    st.markdown("---")
    st.markdown("### 🎯 How to Use")
    st.markdown("""
    1. **Choose a Module**: Select any ML module from the sidebar navigation
    2. **Explore Features**: Each module provides interactive tools and visualizations
    3. **Run Analysis**: Use the built-in datasets or upload your own data
    4. **View Results**: Get detailed insights and predictions
    """)

    with st.sidebar:
        page = st.radio(
            "Select ML Topic:",
            ["🏠 Home", "🧩 Imputation", "⚖️ Categorical Weight", "🔬 Initializers", "🧠 LLM", "⚡ Optimizers", "🔗 Activation/Pooling"],
            index=0
        )
        if page == "🏠 Home":
            st.session_state.ml_page = 'home'
        elif page == "🧩 Imputation":
            st.session_state.ml_page = 'imputation'
        elif page == "⚖️ Categorical Weight":
            st.session_state.ml_page = 'catweight'
        elif page == "🔬 Initializers":
            st.session_state.ml_page = 'initializers'
        elif page == "🧠 LLM":
            st.session_state.ml_page = 'llm'
        elif page == "⚡ Optimizers":
            st.session_state.ml_page = 'optimizers'
        elif page == "🔗 Activation/Pooling":
            st.session_state.ml_page = 'activationpooling'
    if st.session_state.ml_page == 'imputation':
        show_imputation()
    elif st.session_state.ml_page == 'catweight':
        show_categorical_weight()
    elif st.session_state.ml_page == 'initializers':
        show_initializers()
    elif st.session_state.ml_page == 'llm':
        show_llm()
    elif st.session_state.ml_page == 'optimizers':
        show_optimizers()
    elif st.session_state.ml_page == 'activationpooling':
        show_activation_pooling()
