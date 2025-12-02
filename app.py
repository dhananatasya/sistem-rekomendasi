import streamlit as st
import pandas as pd

# Konfigurasi halaman
st.set_page_config(
    page_title="Rekomendasi Makanan Balita",
    page_icon="🍽️",
    layout="wide"
)

# CSS Styling yang lebih menarik
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');
    
    /* Global Styles */
    * {
        font-family: 'Poppins', sans-serif;
    }
    
    /* Background dengan gradient */
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Main container */
    .main .block-container {
        padding: 2rem 3rem;
        max-width: 1200px;
    }
    
    /* Header styling */
    h1 {
        color: white !important;
        text-align: center;
        font-weight: 700 !important;
        font-size: 3rem !important;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        margin-bottom: 0.5rem !important;
        animation: fadeInDown 0.8s ease;
    }
    
    /* Subtitle */
    .subtitle {
        color: white;
        text-align: center;
        font-size: 1.2rem;
        margin-bottom: 2rem;
        opacity: 0.95;
    }
    
    /* Label styling */
    .stSelectbox label, .stNumberInput label {
        color: #333 !important;
        font-weight: 600 !important;
        font-size: 1.1rem !important;
        margin-bottom: 0.5rem !important;
    }
    
    /* Input fields */
    .stSelectbox > div > div, .stNumberInput > div > div > input {
        border-radius: 10px !important;
        border: 2px solid #e0e0e0 !important;
        padding: 0.8rem !important;
        font-size: 1rem !important;
        transition: all 0.3s ease !important;
    }
    
    .stSelectbox > div > div:focus-within, .stNumberInput > div > div > input:focus {
        border-color: #667eea !important;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1) !important;
    }
    
    /* Button styling */
    .stButton > button {
        width: 100%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        color: white !important;
        font-weight: 600 !important;
        font-size: 1.1rem !important;
        padding: 0.8rem 2rem !important;
        border-radius: 10px !important;
        border: none !important;
        transition: all 0.3s ease !important;
        margin-top: 1rem !important;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4) !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.6) !important;
    }
    
    /* Success message */
    .stSuccess {
        background: white !important;
        padding: 1.5rem !important;
        border-radius: 15px !important;
        border-left: 5px solid #4caf50 !important;
        animation: fadeIn 0.5s ease;
    }
    
    /* Info badges */
    .info-badge {
        display: inline-block;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 0.5rem 1.2rem;
        border-radius: 20px;
        margin: 0.3rem;
        font-weight: 600;
        font-size: 0.95rem;
    }
    
    /* Food card container */
    .food-card {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        padding: 1.5rem;
        border-radius: 15px;
        margin-bottom: 1.5rem;
        border: 2px solid transparent;
        transition: all 0.3s ease;
        animation: fadeIn 0.5s ease;
    }
    
    .food-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 30px rgba(0,0,0,0.15);
        border-color: #667eea;
    }
    
    /* Food name */
    .food-name {
        font-size: 1.4rem;
        font-weight: 700;
        color: #333;
        margin-bottom: 1rem;
    }
    
    /* Nutrition info */
    .nutrition-item {
        background: white;
        padding: 0.6rem 1rem;
        border-radius: 10px;
        margin: 0.4rem 0;
        font-size: 0.95rem;
    }
    
    .nutrition-label {
        font-weight: 600;
        color: #667eea;
    }
    
    /* Similarity badge */
    .similarity-badge {
        background: #4caf50;
        color: white;
        padding: 0.5rem 1rem;
        border-radius: 20px;
        display: inline-block;
        font-weight: 600;
        margin-top: 0.5rem;
    }
    
    /* Image container */
    .food-image {
        text-align: center;
        font-size: 4rem;
        padding: 1rem;
        background: pink;
        border-radius: 10px;
        margin-bottom: 1rem;
    }
    
    /* Subheader */
    h2, h3 {
        color: white !important;
        font-weight: 600 !important;
        margin-top: 2rem !important;
    }
    
    /* Animations */
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Responsive */
    @media (max-width: 768px) {
        h1 {
            font-size: 2rem !important;
        }
        .main .block-container {
            padding: 1rem;
        }
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("<h1>🍽️ Rekomendasi Makanan Bergizi</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>untuk Balita Indonesia</p>", unsafe_allow_html=True)

# Load data provinsi
@st.cache_data
def load_provinsi():
    df = pd.read_csv(
        r"D:/kuliah/Semester 4/Rekomendasi Sistem/Prevalensi balita gizi buruk menurut Provinsi di Indonesia PSG 2018.csv",
        header=None
    )
    header_row = df[df.iloc[:, 0].astype(str).str.contains("Provinsi", case=False, na=False)].index[0]
    df.columns = df.iloc[header_row]
    df = df.iloc[header_row + 1:].copy()
    df.rename(columns={"38 Provinsi": "Provinsi"}, inplace=True)
    df = df[["Provinsi"]].dropna()
    return df["Provinsi"].drop_duplicates().sort_values().tolist()

list_provinsi = load_provinsi()

# Form dalam card
st.markdown("<div class='form-card'>", unsafe_allow_html=True)

col1, col2 = st.columns([1, 1])

with col1:
    provinsi = st.selectbox("🗺️ Pilih Provinsi", list_provinsi, key="provinsi")

with col2:
    usia = st.number_input(
        "👶 Masukkan usia anak (0-59 bulan)",
        min_value=0,
        max_value=59,
        step=1,
        key="usia"
    )

search_button = st.button("🔍 Cari Rekomendasi", use_container_width=True)

st.markdown("</div>", unsafe_allow_html=True)

# Proses pencarian
if search_button:
    if usia <= 23:
        file_pkl = "rekomendasi_batita.pkl"
        kategori = "0-23 bulan (Batita)"
    else:
        file_pkl = "rekomendasi_balita.pkl"
        kategori = "24-59 bulan (Balita)"
    
    try:
        # Load rekomendasi
        rekom = pd.read_pickle(file_pkl)
        
        # Info badges
        st.markdown(f"""
        <div style='text-align: center; margin: 2rem 0;'>
            <span class='info-badge'>📍 Provinsi: {provinsi}</span>
            <span class='info-badge'>📊 Kategori: {kategori}</span>
            <span class='info-badge'>👶 Usia: {usia} bulan</span>
        </div>
        """, unsafe_allow_html=True)
        
        # Header rekomendasi
        st.markdown("<h2 style='text-align: center;'>✅ Rekomendasi Makanan Terbaik</h2>", unsafe_allow_html=True)
        
        # Display rekomendasi
        for idx, row in rekom.iterrows():
            st.markdown("<div class='food-card'>", unsafe_allow_html=True)
            
            col_img, col_detail = st.columns([1, 3])
            
            with col_img:
                # Tampilkan gambar atau emoji placeholder
                if pd.notna(row.get("image")) and "http" in str(row["image"]):
                    st.image(row["image"], use_container_width=True)
                else:
                    # Emoji placeholder berdasarkan nama makanan
                    emoji_map = {
                        "bubur": "🥣", "susu": "🥛", "pisang": "🍌", 
                        "telur": "🥚", "ayam": "🍗", "nasi": "🍚",
                        "sayur": "🥬", "ikan": "🐟", "tahu": "🧈",
                        "tempe": "🧈", "wortel": "🥕", "tomat": "🍅"
                    }
                    emoji = "🍽️"
                    nama_lower = str(row['Nama Makanan']).lower()
                    for key, val in emoji_map.items():
                        if key in nama_lower:
                            emoji = val
                            break
                    st.markdown(f"<div class='food-image'>{emoji}</div>", unsafe_allow_html=True)
            
            with col_detail:
                st.markdown(f"<div class='food-name'>{row['Nama Makanan']}</div>", unsafe_allow_html=True)
                
                # Nutrition grid
                col_n1, col_n2 = st.columns(2)
                with col_n1:
                    st.markdown(f"""
                    <div class='nutrition-item'>
                        <span class='nutrition-label'>🔥 Kalori:</span> {row['Kalori']} kcal
                    </div>
                    <div class='nutrition-item'>
                        <span class='nutrition-label'>💪 Protein:</span> {row['Protein']} g
                    </div>
                    """, unsafe_allow_html=True)
                
                with col_n2:
                    st.markdown(f"""
                    <div class='nutrition-item'>
                        <span class='nutrition-label'>🧈 Lemak:</span> {row['Lemak']} g
                    </div>
                    <div class='nutrition-item'>
                        <span class='nutrition-label'>🌾 Karbohidrat:</span> {row['Karbohidrat']} g
                    </div>
                    """, unsafe_allow_html=True)
                
                # Similarity score
                st.markdown(f"""
                <div class='similarity-badge'>
                    ⭐ Similarity Score: {row['Similarity']:.10f}
                </div>
                """, unsafe_allow_html=True)
            
            st.markdown("</div>", unsafe_allow_html=True)
    
    except FileNotFoundError:
        st.error(f"❌ File {file_pkl} tidak ditemukan. Harap jalankan script untuk menghasilkan file .pkl terlebih dahulu.")
    except Exception as e:
        st.error(f"❌ Terjadi kesalahan: {str(e)}")