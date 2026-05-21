# 🌾 E-Kissan Store — Smart Farming Technology Platform

> An AI-powered agriculture platform built to bridge the gap between smallholder farmers and modern farming technology.

---

## 🚜 What Problem It Solves

Most smallholder farmers in India have no reliable access to crop disease diagnosis, affordable inputs, or mechanisation. When a crop shows signs of disease, the typical response is guesswork — by which point an entire harvest may already be lost.

**E-Kissan Store changes that.**

A farmer can photograph a diseased crop, get an instant AI-powered diagnosis with plain-language treatment advice, purchase the right inputs through the in-app marketplace, and book nearby machinery — all in one place.

---

## 🧠 Core Modules

### 1. 🦠 Crop Disease Detection (ML + LLM)
- CNN-based image classifier trained on annotated crop disease datasets
- Structured output (disease name, confidence, severity) passed as JSON to GPT-4
- LLM generates plain-language farmer advice — **not** generic responses
- Below 65% confidence → system honestly admits uncertainty and recommends an agronomist
- This design decision was deliberate: a system that says "I'm not sure" at the right moment builds far more farmer trust than one that confidently misleads

### 2. 🛒 Digital Marketplace
- Farmers buy and sell fertilisers, pesticides, and seeds directly
- Post-diagnosis smart recommendations surface relevant inputs automatically
- No middlemen — fair prices, delivered to the doorstep

### 3. 🚜 Machinery Rental System
- Aggregates tractor and equipment availability from local providers
- Farmers book by location and time window — pay only for days needed
- Directly eliminates the ownership-cost barrier for smallholder mechanisation

### 4. 📚 Latest Technology in Farming (RAG Pipeline)
- Retrieval-Augmented Generation pipeline for current agricultural knowledge
- Covers drip irrigation, drone spraying, soil health, crop insurance, organic farming
- Content summarised in simple, farmer-friendly language with source citations

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Language | Python 3.10+ |
| Frontend | Streamlit |
| LLM | OpenAI GPT-4 |
| RAG Pipeline | LangChain + FAISS |
| ML Framework | TensorFlow / PyTorch (CNN classifier) |
| Data Processing | Pandas, NumPy |

---

## ⚙️ Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/e-kissan-store.git
cd e-kissan-store
```

### 2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up your API key
```bash
cp .env.example .env
# Open .env and add your OpenAI API key
```

### 5. Run the application
```bash
streamlit run app/main.py
```

Then open your browser at `http://localhost:8501`

---

## 📁 Project Structure

```
e-kissan-store/
├── app/
│   ├── main.py                        # Streamlit entry point
│   ├── disease_detection/
│   │   └── detector.py                # CNN + LLM crop diagnosis
│   ├── marketplace/
│   │   └── store.py                   # Product catalogue and cart
│   ├── machinery_rental/
│   │   └── rental.py                  # Equipment booking system
│   └── farming_insights/
│       └── rag_insights.py            # RAG-powered Q&A
├── models/                            # Trained ML model weights
├── data/                              # Sample datasets
├── requirements.txt
├── .env.example
└── README.md
```

---

## 💡 Key Engineering Decisions

**Why structured JSON between CNN and LLM?**
Early versions simply appended the disease label to a generic prompt. The LLM would sometimes hallucinate treatment steps for less common diseases. The fix was to format the classifier output as a validated JSON payload and constrain the LLM to only use that context — preventing drift into generic or incorrect advice.

**Why a confidence threshold?**
Below 65% confidence, the system tells the farmer it is not certain and recommends consulting a local agronomist. This felt counterintuitive at first — admitting uncertainty in a product meant to be helpful. But it was the right call for farmer trust.

**Why RAG for the education module?**
Agriculture technology evolves fast. A static knowledge base goes stale. RAG lets us pull from an up-to-date document store and generate responses grounded in current information, with source citations the farmer can verify.

---

## 🎥 Demo

👉 [Watch the demo video here](https://your-demo-link)

---

## 🌱 About This Project

Agriculture is the backbone of India's economy, yet smallholder farmers remain chronically underserved by technology. E-Kissan Store is my attempt to change that — combining machine learning, LLM pipelines, and practical UX design into something a farmer with a smartphone can actually use.

---

## 👤 Author

**Kalluri Surendra Reddy**
📧 surendrareddykalluri7@gmail.com
🔗 [LinkedIn](https://www.linkedin.com/in/kalluri-surendra-reddy-8a50b0223/)
