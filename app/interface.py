import sys
from pathlib import Path
import hashlib
import pandas as pd
import streamlit as st
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from src.parsing import parse_resume
from src.skills import skill_gap
from src.recommender import JobRecommender
st.set_page_config(page_title='MATCHIQ',page_icon='🔎',layout='wide')
st.title('MATCHIQ')
st.caption('Semantic job discovery • Technical skill gap analysis')
st.info('Demo catalog: fictional jobs, not active vacancies. Upload a job CSV to search your own catalog. Resume text is processed in this app session; avoid sensitive personal information on public hosts.')
@st.cache_resource
def load_model():
    from src.embedder import ResumeJobEmbedder
    return ResumeJobEmbedder()
@st.cache_data
def demo_jobs(): return pd.read_csv(ROOT/'data/jobs.csv')
with st.sidebar:
    st.header('Search settings')
    catalog=st.file_uploader('Optional job catalog CSV (title, company, location, description)',type=['csv'])
    k=st.slider('Number of results',1,20,5)
    st.markdown('[Upstream project](https://github.com/itistamtran/resume_job_match)')
try:
    jobs=pd.read_csv(catalog) if catalog else demo_jobs()
    required=['title','company','location','description']
    if not set(required)<=set(jobs.columns) or jobs.empty or len(jobs)>2000: raise ValueError('CSV needs the four required columns and 1–2,000 rows.')
    jobs=jobs[required].fillna('').astype(str)
    if not jobs.description.str.strip().all(): raise ValueError('Every job needs a description.')
except Exception as e:
    st.error(str(e)); st.stop()
mode=st.radio('Resume input',['Sample resume','Upload resume','Paste text'],horizontal=True)
text=''
try:
    if mode=='Sample resume': text='Engineering student with Python, Git, Linux, FastAPI, machine learning and embedded systems experience.'
    elif mode=='Upload resume':
        file=st.file_uploader('Resume',type=['pdf','docx','txt'])
        if file: text=parse_resume(file.name,file.getvalue())
    else: text=st.text_area('Resume text',height=180)
except Exception as e: st.error(str(e))
key=hashlib.sha256((text+jobs.to_csv(index=False)+str(k)).encode()).hexdigest()
if st.session_state.get('key')!=key:
    st.session_state.pop('results',None); st.session_state['key']=key
if st.button('Find matching jobs',type='primary',disabled=not text.strip()):
    try:
        with st.spinner('Loading model and ranking jobs (first run downloads model weights)...'):
            model=load_model()
            vectors=model.encode_jobs((jobs.title+' '+jobs.description).tolist())
            results=JobRecommender(vectors,jobs).recommend(text,model,min(k,len(jobs)))
            st.session_state['results']=results
    except Exception as e: st.error(f'Matching failed: {e}. Check model download access and dependencies.')
if 'results' in st.session_state:
    st.subheader('Ranked matches')
    st.caption('Cosine similarity is not a hiring probability. Skill coverage is a separate vocabulary-based measure.')
    for _,row in st.session_state['results'].iterrows():
        with st.container(border=True):
            st.subheader(row.title); st.text(f'{row.company} | {row.location}')
            st.metric('Cosine similarity',f'{row.similarity_score:.3f}')
            gap=skill_gap(text,row.description)
            st.metric('Recognised skill coverage',f"{gap['coverage']}%" if gap['coverage'] is not None else 'N/A')
            st.write('**Matched skills:** '+(', '.join(gap['matched']) or 'None detected'))
            st.write('**Skills not found in resume:** '+(', '.join(gap['missing']) or 'None detected'))
            with st.expander('Job description'): st.text(row.description)
    st.download_button('Download results CSV',st.session_state['results'].to_csv(index=False),'matchiq-results.csv','text/csv')
st.caption('Adapted from Resume Job Match by itistamtran. Skill gaps are text signals, not proof of ability or hiring eligibility.')
