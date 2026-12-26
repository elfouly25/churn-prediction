import streamlit as st
import joblib
import pandas as pd

st.set_page_config(page_title="Churn Predictor", page_icon="📉")

TEXT = {
    "en": {
        "title": "Customer Churn Predictor",
        "intro": "Enter a customer's details to estimate their risk of leaving.",
        "tenure": "Tenure (months)",
        "monthly": "Monthly charges ($)",
        "contract": "Contract",
        "internet": "Internet service",
        "payment": "Payment method",
        "paperless": "Paperless billing",
        "security": "Online security",
        "support": "Tech support",
        "result": "Result",
        "score": "Churn risk score",
        "high": "High risk: contact this customer with a retention offer.",
        "medium": "Medium risk: keep an eye on this customer.",
        "low": "Low risk.",
        "caption": "The score ranks customers by risk. It is not an exact probability, "
                   "because the model was trained with balanced class weights.",
        "contract_opts": {
            "Month-to-month": "Month-to-month",
            "One year": "One year",
            "Two year": "Two year"},
        "internet_opts": {
            "Fiber optic": "Fiber optic",
            "DSL": "DSL",
            "No": "No internet"},
        "payment_opts": {
            "Electronic check": "Electronic check",
            "Mailed check": "Mailed check",
            "Bank transfer (automatic)": "Bank transfer (automatic)",
            "Credit card (automatic)": "Credit card (automatic)"},
    },
    "it": {
        "title": "Previsione dell'abbandono dei clienti",
        "intro": "Inserisci i dati di un cliente per stimare il rischio che abbandoni.",
        "tenure": "Anzianità (mesi)",
        "monthly": "Spesa mensile ($)",
        "contract": "Contratto",
        "internet": "Servizio internet",
        "payment": "Metodo di pagamento",
        "paperless": "Fatturazione senza carta",
        "security": "Sicurezza online",
        "support": "Assistenza tecnica",
        "result": "Risultato",
        "score": "Punteggio di rischio di abbandono",
        "high": "Rischio alto: contatta il cliente con un'offerta di fidelizzazione.",
        "medium": "Rischio medio: tieni d'occhio questo cliente.",
        "low": "Rischio basso.",
        "caption": "Il punteggio classifica i clienti in base al rischio. Non è una probabilità "
                   "esatta, perché il modello è stato addestrato con pesi di classe bilanciati.",
        "contract_opts": {
            "Month-to-month": "Mensile",
            "One year": "Annuale",
            "Two year": "Biennale"},
        "internet_opts": {
            "Fiber optic": "Fibra ottica",
            "DSL": "DSL",
            "No": "Nessuno"},
        "payment_opts": {
            "Electronic check": "Assegno elettronico",
            "Mailed check": "Assegno postale",
            "Bank transfer (automatic)": "Bonifico bancario (automatico)",
            "Credit card (automatic)": "Carta di credito (automatico)"},
    },
    "ar": {
        "title": "متنبئ فقدان العملاء",
        "intro": "أدخل بيانات العميل لتقدير خطر مغادرته.",
        "tenure": "مدة الاشتراك (بالأشهر)",
        "monthly": "الرسوم الشهرية ($)",
        "contract": "العقد",
        "internet": "خدمة الإنترنت",
        "payment": "طريقة الدفع",
        "paperless": "فاتورة إلكترونية (بدون ورق)",
        "security": "الحماية عبر الإنترنت",
        "support": "الدعم الفني",
        "result": "النتيجة",
        "score": "درجة خطر فقدان العميل",
        "high": "خطر مرتفع: تواصل مع هذا العميل بعرض للاحتفاظ به.",
        "medium": "خطر متوسط: راقب هذا العميل.",
        "low": "خطر منخفض.",
        "caption": "تصنّف الدرجة العملاء حسب الخطر، وهي ليست احتمالاً دقيقاً "
                   "لأن النموذج دُرّب بأوزان فئات متوازنة.",
        "contract_opts": {
            "Month-to-month": "شهري",
            "One year": "سنوي",
            "Two year": "لمدة سنتين"},
        "internet_opts": {
            "Fiber optic": "ألياف ضوئية",
            "DSL": "DSL",
            "No": "لا يوجد"},
        "payment_opts": {
            "Electronic check": "شيك إلكتروني",
            "Mailed check": "شيك بريدي",
            "Bank transfer (automatic)": "تحويل بنكي (تلقائي)",
            "Credit card (automatic)": "بطاقة ائتمان (تلقائي)"},
    },
}

LANGS = {"English": "en", "Italiano": "it", "العربية": "ar"}
choice = st.sidebar.selectbox("Language / Lingua / اللغة", list(LANGS.keys()))
lang = LANGS[choice]
t = TEXT[lang]

# Right-to-left layout for Arabic
if lang == "ar":
    st.markdown(
        """
        <style>
        .stApp [data-testid="stMarkdownContainer"],
        .stApp label,
        .stApp [data-testid="stMetric"],
        .stApp [data-testid="stAlert"] {
            direction: rtl;
            text-align: right;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


@st.cache_resource
def load_model():
    return joblib.load("model.pkl"), joblib.load("columns.pkl")


model, columns = load_model()

st.title(t["title"])
st.write(t["intro"])

col1, col2 = st.columns(2)
with col1:
    tenure = st.slider(t["tenure"], 0, 72, 12)
    monthly = st.slider(t["monthly"], 18, 120, 70)
    contract = st.selectbox(
        t["contract"], list(t["contract_opts"].keys()),
        format_func=lambda x: t["contract_opts"][x])
    internet = st.selectbox(
        t["internet"], list(t["internet_opts"].keys()),
        format_func=lambda x: t["internet_opts"][x])
with col2:
    payment = st.selectbox(
        t["payment"], list(t["payment_opts"].keys()),
        format_func=lambda x: t["payment_opts"][x])
    paperless = st.checkbox(t["paperless"], value=True)
    security = st.checkbox(t["security"])
    support = st.checkbox(t["support"])

# Start with every column at 0, then fill in the user's choices
row = pd.DataFrame(0, index=[0], columns=columns)


def set_col(name, value=1):
    if name in row.columns:
        row[name] = value


set_col("tenure", tenure)
set_col("MonthlyCharges", monthly)
set_col("TotalCharges", tenure * monthly)

if contract != "Month-to-month":
    set_col(f"Contract_{contract}")

if internet == "No":
    set_col("InternetService_No")
    for service in ["OnlineSecurity", "OnlineBackup", "DeviceProtection",
                    "TechSupport", "StreamingTV", "StreamingMovies"]:
        set_col(f"{service}_No internet service")
else:
    if internet == "Fiber optic":
        set_col("InternetService_Fiber optic")
    if security:
        set_col("OnlineSecurity_Yes")
    if support:
        set_col("TechSupport_Yes")

if payment == "Electronic check":
    set_col("PaymentMethod_Electronic check")
elif payment == "Mailed check":
    set_col("PaymentMethod_Mailed check")
elif payment == "Credit card (automatic)":
    set_col("PaymentMethod_Credit card (automatic)")

if paperless:
    set_col("PaperlessBilling_Yes")

score = model.predict_proba(row[columns])[0][1]

st.subheader(t["result"])
st.metric(t["score"], f"{score:.2f}")
st.progress(min(float(score), 1.0))

if score >= 0.6:
    st.error(t["high"])
elif score >= 0.4:
    st.warning(t["medium"])
else:
    st.success(t["low"])

st.caption(t["caption"])