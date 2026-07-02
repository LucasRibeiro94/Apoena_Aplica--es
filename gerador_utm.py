import streamlit as st
import urllib.parse
from datetime import datetime
import os


st.set_page_config(page_title="Gerador de UTM - Apoena", layout="centered")

caminho_logo = "logo.jpeg"


col_logo, col_titulo = st.columns([1, 4])

with col_logo:
    if os.path.exists(caminho_logo):

        st.image(caminho_logo, width=80)

with col_titulo:
    
    st.title("Gerador de Links com UTM")

st.markdown("Preencha os campos abaixo para gerar seu link rastreável dentro dos padrões.")


fontes_validas = ["google", "meta_ads", "youtube", "instagram_bio", "site", "crm_email", "whatsapp"]
midias_validas = ["cpc", "video", "stories", "feed", "newsletter", "organic", "link_clicavel"]

with st.form("gerador_utm"):
    url_base = st.text_input("URL de Destino (Ex: https://apoena.com.br/pagina):")
    
    col1, col2 = st.columns(2)
    with col1:
        utm_source = st.selectbox("Origem da UTM (utm_source):", fontes_validas)
    with col2:
        utm_medium = st.selectbox("Mídia da UTM (utm_medium):", midias_validas)
        
    utm_campaign_raw = st.text_input("Nome da Campanha (utm_campaign):", placeholder="Ex: lancamento_julho_2026")
    
    submetido = st.form_submit_button("Gerar e Salvar Link")

if submetido:
    if not url_base or not utm_campaign_raw:
        st.error("❌ Por favor, preencha os campos obrigatórios: URL de Destino e Nome da Campanha.")
    else:
        campanha_tratada = utm_campaign_raw.strip().lower().replace(" ", "_")
        campanha_encoded = urllib.parse.quote(campanha_tratada)
        
        conector = "&" if "?" in url_base else "?"
        url_final = f"{url_base}{conector}utm_source={utm_source}&utm_medium={utm_medium}&utm_campaign={campanha_encoded}"
        
        st.success("✅ Link gerado com sucesso! Copie a URL abaixo:")
        st.code(url_final, language="text")
        
        dados_link = {
            "Data_Criacao": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "URL_Base": url_base,
            "Utm_Source": utm_source,
            "Utm_Medium": utm_medium,
            "Utm_Campaign": campanha_tratada,
            "URL_Final": url_final
        }
        st.caption("Registro de rastreamento estruturado internamente.")