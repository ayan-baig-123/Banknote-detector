
import streamlit as st
import pandas as pd
import numpy as np
from sklearn.svm import SVC
from sklearn.model_selection import train_test_split
import time

st.set_page_config(page_title="Cyber AI Core", page_icon="⚡", layout="wide")

st.markdown("""
<style>
#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

.stApp{
background:
radial-gradient(circle at top,#03161d 0%,#000000 75%);
color:#00F7FF;
}

.stApp:before{
content:"";
position:fixed;
top:0;
left:0;
width:100%;
height:100%;
background-image:
linear-gradient(rgba(0,255,255,.05) 1px, transparent 1px),
linear-gradient(90deg, rgba(0,255,255,.05) 1px, transparent 1px);
background-size:40px 40px;
z-index:-1;
animation:gridmove 10s linear infinite;
}

@keyframes gridmove{
0%{transform:translateY(0px);}
100%{transform:translateY(40px);}
}

.title{
text-align:center;
font-size:48px;
font-weight:900;
color:#00F7FF;
text-shadow:0 0 12px #00F7FF,0 0 30px #0077ff;
}

.scan{
height:4px;
background:linear-gradient(90deg,transparent,#00F7FF,transparent);
animation:scan 1.8s infinite linear;
margin-bottom:15px;
}

@keyframes scan{
0%{transform:translateX(-100%);}
100%{transform:translateX(100%);}
}

div[data-testid="stMetric"]{
background:rgba(0,255,255,.05);
border:1px solid rgba(0,255,255,.3);
border-radius:15px;
padding:10px;
box-shadow:0 0 15px rgba(0,255,255,.15);
}

.stButton>button{
width:100%;
height:55px;
font-size:18px;
font-weight:bold;
border-radius:12px;
background:linear-gradient(90deg,#00F7FF,#0077FF);
color:black;
box-shadow:0 0 20px #00F7FF;
}

.stButton>button:hover{
transform:scale(1.02);
}

.cyber{
padding:15px;
border-radius:16px;
border:1px solid rgba(0,255,255,.25);
background:rgba(0,255,255,.03);
box-shadow:0 0 10px rgba(0,255,255,.12);
}

.radar{
width:180px;
height:180px;
border:2px solid #00F7FF;
border-radius:50%;
margin:auto;
position:relative;
overflow:hidden;
box-shadow:0 0 25px #00F7FF;
}

.radar:before{
content:"";
position:absolute;
left:50%;
top:50%;
width:50%;
height:2px;
background:#00F7FF;
transform-origin:left;
animation:rot 3s linear infinite;
}

@keyframes rot{
0%{transform:rotate(0deg);}
100%{transform:rotate(360deg);}
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="title">⚡ CYBER AI CONTROL CORE ⚡</div>', unsafe_allow_html=True)
st.markdown('<div class="scan"></div>', unsafe_allow_html=True)

uploaded = st.file_uploader("📂 Upload Dataset", type=["csv"])

if uploaded:
    df = pd.read_csv(uploaded)
else:
    df = pd.read_csv("data.csv")

X = df.drop("class", axis=1)
y = df["class"]

x_train,x_test,y_train,y_test=train_test_split(
    X,y,test_size=0.2,random_state=42
)

model=SVC(kernel="linear")
model.fit(x_train,y_train)
acc=model.score(x_test,y_test)

a,b,c,d=st.columns(4)
a.metric("SYSTEM","ONLINE")
b.metric("MODEL","SVM")
c.metric("ACCURACY",f"{acc:.2%}")
d.metric("STATUS","READY")

left,right=st.columns([1.4,1])

with left:
    st.markdown('<div class="cyber"><h3>📊 LIVE DATA STREAM</h3></div>',unsafe_allow_html=True)
    st.dataframe(df.head(15),use_container_width=True,height=320)

    st.markdown('<div class="cyber"><h3>🧠 AI CONSOLE</h3></div>',unsafe_allow_html=True)
    st.code(f"""
SYSTEM      : ONLINE
MODEL       : SVM LINEAR
ROWS        : {df.shape[0]}
FEATURES    : {df.shape[1]}
AI CORE     : ACTIVE
""")

with right:
    st.markdown('<div class="radar"></div>',unsafe_allow_html=True)
    st.write("")

    v1=st.number_input("Variance")
    v2=st.number_input("Skewness")
    v3=st.number_input("Curtosis")
    v4=st.number_input("Entropy")

    if "history" not in st.session_state:
        st.session_state.history=[]

    if st.button("⚡ INITIATE SCAN"):
        bar=st.progress(0)

        for i in range(101):
            time.sleep(0.01)
            bar.progress(i)

        log=st.empty()

        msgs=[
            "🧠 Initializing AI Core...",
            "📡 Scanning Feature Vector...",
            "⚡ Matching Neural Pattern...",
            "🔮 Finalizing Prediction..."
        ]

        txt=""
        for m in msgs:
            txt+=m+"\n"
            log.code(txt)
            time.sleep(0.45)

        pred=model.predict(np.array([[v1,v2,v3,v4]]))[0]

        result="AUTHENTIC" if pred==1 else "FAKE"

        st.session_state.history.append({
            "Variance":v1,
            "Skewness":v2,
            "Curtosis":v3,
            "Entropy":v4,
            "Result":result
        })

        if pred==1:
            st.success("✔ AUTHENTIC BANKNOTE DETECTED")
            st.balloons()
        else:
            st.error("❌ FAKE BANKNOTE DETECTED")

st.markdown("---")
st.subheader("📜 Scan History")

if st.session_state.history:
    st.dataframe(
        pd.DataFrame(st.session_state.history),
        use_container_width=True
    )

st.markdown(
"<center><h4 style='color:#00F7FF;'>⚡ CYBER NEURAL AI SYSTEM • PRODUCT EDITION ⚡</h4></center>",
unsafe_allow_html=True
)
