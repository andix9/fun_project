import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image
import os

# Konfigurasi halaman
st.set_page_config(
    page_title="Personality Quiz - Discover Your Type",
    page_icon="🧠",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# CSS untuk styling
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');
    
    * {
        font-family: 'Poppins', sans-serif;
    }
    
    .main {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        padding: 2rem;
    }
    
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #6C63FF 0%, #3a36b0 100%);
        color: white;
        border: none;
        padding: 0.8rem 1.5rem;
        border-radius: 12px;
        font-size: 1.1rem;
        font-weight: 600;
        transition: all 0.3s ease;
        margin-top: 1.5rem;
    }
    
    .stButton>button:hover {
        transform: translateY(-3px);
        box-shadow: 0 6px 12px rgba(108, 99, 255, 0.4);
    }
    
    .question-card {
        background-color: white;
        padding: 2.5rem;
        border-radius: 20px;
        box-shadow: 0 8px 16px rgba(0, 0, 0, 0.1);
        margin-bottom: 2rem;
        transition: all 0.3s ease;
    }
    
    .question-card:hover {
        box-shadow: 0 12px 20px rgba(0, 0, 0, 0.15);
    }
    
    .result-card {
        background: linear-gradient(135deg, #6C63FF 0%, #3a36b0 100%);
        color: white;
        padding: 3rem;
        border-radius: 20px;
        box-shadow: 0 10px 20px rgba(0, 0, 0, 0.2);
        margin-bottom: 2rem;
        text-align: center;
    }
    
    .option {
        background-color: #f8f9fa;
        padding: 1.2rem;
        border-radius: 12px;
        margin: 0.8rem 0;
        cursor: pointer;
        transition: all 0.3s ease;
        border: 2px solid #e9ecef;
        font-size: 1rem;
    }
    
    .option:hover {
        border-color: #6C63FF;
        transform: translateY(-3px);
        box-shadow: 0 4px 8px rgba(108, 99, 255, 0.2);
    }
    
    .option.selected {
        border-color: #6C63FF;
        background: linear-gradient(135deg, rgba(108, 99, 255, 0.1) 0%, rgba(58, 54, 176, 0.1) 100%);
        transform: scale(1.02);
    }
    
    h1 {
        color: #2a2a2a;
        text-align: center;
        margin-bottom: 1.5rem;
        font-weight: 700;
    }
    
    h2 {
        color: #2a2a2a;
        margin-bottom: 1.2rem;
    }
    
    .result-title {
        color: white;
        font-size: 2.8rem;
        font-weight: 700;
        margin-bottom: 1.5rem;
    }
    
    .result-description {
        font-size: 1.2rem;
        line-height: 1.8;
        margin-bottom: 1.5rem;
    }
    
    .programmer {
        color: #6C63FF;
        font-weight: 700;
    }
    
    .designer {
        color: #FF6584;
        font-weight: 700;
    }
    
    .analyst {
        color: #36B37E;
        font-weight: 700;
    }
    
    .emoji {
        font-size: 2.5rem;
        margin-right: 0.8rem;
        vertical-align: middle;
    }
    
    .progress-bar {
        height: 12px;
        border-radius: 10px;
        background-color: #e9ecef;
        margin-bottom: 2rem;
        overflow: hidden;
    }
    
    .progress-fill {
        height: 100%;
        background: linear-gradient(135deg, #6C63FF 0%, #3a36b0 100%);
        border-radius: 10px;
        transition: width 0.5s ease;
    }
    
    .score-card {
        background-color: white;
        padding: 1.5rem;
        border-radius: 15px;
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
        margin: 1rem 0;
    }
    
    /* Style untuk radio button yang tersembunyi */
    .stRadio > div {
        display: none;
    }
    
    .gif-container {
        display: flex;
        justify-content: center;
        margin: 2rem 0;
    }
    
    .gif-container img {
        border-radius: 15px;
        box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
        max-width: 100%;
        height: auto;
    }
</style>
""", unsafe_allow_html=True)

# Data pertanyaan dan opsi
questions = [
    {
        "question": "1. Aktivitas apa yang paling kamu nikmati?",
        "options": [
            "Membuat kode program yang kompleks",
            "Mendesain antarmuka yang menarik",
            "Menganalisis data untuk menemukan pola"
        ],
        "weights": {
            "programmer": 2,
            "designer": 0,
            "analyst": 0
        }
    },
    {
        "question": "2. Tools apa yang paling sering kamu gunakan?",
        "options": [
            "Visual Studio Code",
            "Figma atau Adobe XD",
            "Python dengan library data science"
        ],
        "weights": {
            "programmer": 2,
            "designer": 0,
            "analyst": 0
        }
    },
    {
        "question": "3. Apa motto hidup kamu?",
        "options": [
            "There's no problem that can't be solved with code",
            "Design is not just what it looks like, it's how it works",
            "Without data, you're just another person with an opinion"
        ],
        "weights": {
            "programmer": 2,
            "designer": 0,
            "analyst": 0
        }
    },
    {
        "question": "4. Bagaimana kamu menyelesaikan masalah?",
        "options": [
            "Dengan menulis algoritma yang efisien",
            "Dengan membuat desain yang user-friendly",
            "Dengan menganalisis data untuk pengambilan keputusan"
        ],
        "weights": {
            "programmer": 2,
            "designer": 0,
            "analyst": 0
        }
    },
    {
        "question": "5. Projek seperti apa yang paling menarik untukmu?",
        "options": [
            "Membangun aplikasi dengan fitur canggih",
            "Mendesain pengalaman pengguna yang intuitif",
            "Menemukan insight dari kumpulan data besar"
        ],
        "weights": {
            "programmer": 2,
            "designer": 0,
            "analyst": 0
        }
    }
]

# URL GIF untuk setiap hasil
gif_urls = {
    "programmer": "https://media.giphy.com/media/Ll22OhMLAlVDb8UQWe/giphy.gif",  # GIF programming
    "designer": "https://media.giphy.com/media/3o7TKsQ8UQ4l4LhGz6/giphy.gif",    # GIF design
    "analyst": "https://media.giphy.com/media/3o7TKsQ8UQ4l4LhGz6/giphy.gif"     # GIF data analysis
}

# Inisialisasi state untuk quiz
if 'answers' not in st.session_state:
    st.session_state.answers = [None] * len(questions)
if 'quiz_submitted' not in st.session_state:
    st.session_state.quiz_submitted = False
if 'show_result' not in st.session_state:
    st.session_state.show_result = False

# Fungsi untuk submit quiz
def submit_quiz():
    if None in st.session_state.answers:
        st.warning("Silakan jawab semua pertanyaan sebelum melihat hasil!")
    else:
        st.session_state.quiz_submitted = True
        st.session_state.show_result = True

# Fungsi untuk reset quiz
def reset_quiz():
    st.session_state.answers = [None] * len(questions)
    st.session_state.quiz_submitted = False
    st.session_state.show_result = False

# Tampilan utama
st.markdown('<div class="main">', unsafe_allow_html=True)
st.title("🧠 Personality Quiz")
st.markdown("### Temukan kepribadian profesionalmu dengan quiz singkat ini!")

# Tampilkan progress bar
progress = sum(1 for ans in st.session_state.answers if ans is not None) / len(questions)
st.markdown(f"""
<div class="progress-bar">
    <div class="progress-fill" style="width: {progress * 100}%"></div>
</div>
""", unsafe_allow_html=True)

# Tampilkan pertanyaan
for i, q in enumerate(questions):
    st.markdown(f'<div class="question-card">', unsafe_allow_html=True)
    st.markdown(f'<h2>{q["question"]}</h2>', unsafe_allow_html=True)
    
    # Gunakan radio buttons dengan format horizontal dan custom styling
    option_key = f"q_{i}"
    options_list = q["options"]
    
    # Buat radio button yang tersembunyi dengan CSS
    selected_option = st.radio(
        q["question"],
        options_list,
        key=option_key,
        index=st.session_state.answers[i] if st.session_state.answers[i] is not None else None,
        horizontal=True,
        label_visibility="collapsed"
    )
    
    # Simpan jawaban
    if selected_option:
        selected_index = options_list.index(selected_option)
        if st.session_state.answers[i] != selected_index:
            st.session_state.answers[i] = selected_index
            st.rerun()
    
    # Tampilkan opsi dengan styling custom
    col1, col2, col3 = st.columns(3)
    for j, option in enumerate(options_list):
        is_selected = st.session_state.answers[i] == j
        css_class = "option selected" if is_selected else "option"
        
        with [col1, col2, col3][j]:
            if st.button(option, key=f"{option_key}_{j}", use_container_width=True):
                st.session_state.answers[i] = j
                st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)

# Tombol submit
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.button("Lihat Hasil", on_click=submit_quiz)

# Tampilkan hasil jika quiz sudah disubmit
if st.session_state.show_result:
    # Hitung skor
    scores = {
        "programmer": 0,
        "designer": 0,
        "analyst": 0
    }
    
    for i, answer in enumerate(st.session_state.answers):
        if answer == 0:
            scores["programmer"] += questions[i]["weights"]["programmer"]
        elif answer == 1:
            scores["designer"] += questions[i]["weights"]["designer"]
        elif answer == 2:
            scores["analyst"] += questions[i]["weights"]["analyst"]
    
    # Tentukan hasil
    max_score = max(scores.values())
    if scores["programmer"] == max_score:
        result = "PROGRAMMER"
        emoji = "💻"
        description = """
        <span class='emoji'>💻</span> Kamu adalah seorang <span class='programmer'><strong>Programmer</strong></span>!<br><br>
        Programmer adalah orang yang menciptakan perangkat lunak dan aplikasi. 
        Mereka memiliki kemampuan untuk memecahkan masalah dan menciptakan solusi inovatif.
        Keahlian teknis dan logika yang kuat adalah ciri khas seorang programmer.
        """
        color = "#6C63FF"
        gif_url = gif_urls["programmer"]
    elif scores["designer"] == max_score:
        result = "UI/UX DESIGNER"
        emoji = "🎨"
        description = """
        <span class='emoji'>🎨</span> Kamu adalah seorang <span class='designer'><strong>UI/UX Designer</strong></span>!<br><br>
        UI/UX Designer adalah kreator di balik pengalaman pengguna yang menarik dan intuitif. 
        Mereka menggabungkan estetika dengan fungsionalitas untuk menciptakan desain yang memukau.
        Perhatian terhadap detail dan empati terhadap pengguna adalah kekuatan utama seorang designer.
        """
        color = "#FF6584"
        gif_url = gif_urls["designer"]
    else:
        result = "DATA ANALYST"
        emoji = "📊"
        description = """
        <span class='emoji'>📊</span> Kamu adalah seorang <span class='analyst'><strong>Data Analyst</strong></span>!<br><br>
        Data Analyst adalah penjelajah dunia data yang menemukan pola dan insight berharga. 
        Mereka mengubah data mentah menjadi informasi yang dapat ditindaklanjuti untuk pengambilan keputusan.
        Kemampuan analitis dan curiousity adalah ciri khas seorang data analyst.
        """
        color = "#36B37E"
        gif_url = gif_urls["analyst"]
    
    # Tampilkan hasil
    st.markdown(f'<div class="result-card">', unsafe_allow_html=True)
    st.markdown(f'<h2 class="result-title">{emoji} {result}</h2>', unsafe_allow_html=True)
    
    # Tampilkan GIF
    st.markdown(f'<div class="gif-container"><img src="{gif_url}" alt="{result} GIF"></div>', unsafe_allow_html=True)
    
    st.markdown(f'<div class="result-description">{description}</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Visualisasi skor
    fig, ax = plt.subplots(figsize=(10, 6))
    
    categories = ['Programmer', 'UI/UX Designer', 'Data Analyst']
    values = [scores['programmer'], scores['designer'], scores['analyst']]
    
    colors = ['#6C63FF', '#FF6584', '#36B37E']
    bars = ax.bar(categories, values, color=colors)
    
    # Tambahkan nilai di atas setiap bar
    for bar, value in zip(bars, values):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + 0.05,
                f'{value}', ha='center', va='bottom', fontweight='bold', fontsize=12)
    
    ax.set_ylim(0, max(values) + 1)
    ax.set_ylabel('Skor', fontweight='bold', fontsize=12)
    ax.set_title('Hasil Personality Quiz', fontweight='bold', fontsize=14, pad=20)
    
    # Styling grafik
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_alpha(0.5)
    ax.spines['bottom'].set_alpha(0.5)
    ax.tick_params(axis='x', which='major', labelsize=11)
    ax.grid(axis='y', alpha=0.3)
    
    st.pyplot(fig)
    
    # Tombol reset
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.button("Coba Lagi", on_click=reset_quiz)

st.markdown('</div>', unsafe_allow_html=True)