"""Run: streamlit run projects/governance_workbench/app.py"""
import json
import streamlit as st
from core import profile_csv, save_asset, list_assets, enrich_glossary

st.set_page_config(page_title='Governance Workbench', layout='wide')
st.title('Governance Workbench')
st.caption('Synthetic data only · Explainable classification · Steward-reviewed metadata')
sample = 'customer_id,email,balance\nC001,alex@example.test,100\nC002,invalid,-20\nC002,,50\n'
with st.sidebar:
    st.header('Register a data asset')
    name = st.text_input('Asset name', 'Synthetic customer master')
    owner = st.text_input('Accountable owner', 'Demo data steward')
    upload = st.file_uploader('Synthetic CSV (1 MB maximum)', type=['csv'])
    use_ai = st.checkbox('Enrich glossary with local Ollama (requires installed model)')
    model = st.text_input('Local model', 'llama3.2')
    run = st.button('Analyze asset', type='primary')
if run:
    try:
        text = upload.getvalue().decode('utf-8-sig') if upload else sample
        report = profile_csv(text)
        if use_ai: report = enrich_glossary(report,model)
        st.session_state['report']=report
    except Exception as exc:
        st.error('Analysis failed: '+str(exc))
report = st.session_state.get('report')
if report:
    a,b,c=st.columns(3)
    a.metric('Records',report['row_count'])
    b.metric('Cataloged columns',len(report['columns']))
    c.metric('Rule violations',sum(r['violations'] for col in report['columns'] for r in col['rules']))
    catalog,glossary,quality=st.tabs(['Metadata & classification','Business glossary','Data quality'])
    with catalog:
        st.dataframe([{k:v for k,v in col.items() if k not in ('glossary','rules')} for col in report['columns']],use_container_width=True)
    with glossary:
        st.dataframe([{'column':col['name'],**col['glossary']} for col in report['columns']],use_container_width=True)
    with quality:
        st.dataframe([{'column':col['name'],**rule} for col in report['columns'] for rule in col['rules']],use_container_width=True)
    st.download_button('Export metadata JSON', json.dumps(report,indent=2),'governance-report.json','application/json')
    if st.button('Save asset to local catalog'):
        try:
            save_asset('governance_catalog.sqlite',name,owner,report)
            st.success('Asset saved. Raw records were not persisted.')
        except ValueError as exc: st.error(str(exc))
st.subheader('Registered assets')
for asset in list_assets('governance_catalog.sqlite'):
    with st.expander(asset['name']+' · '+asset['owner']): st.json(asset)
