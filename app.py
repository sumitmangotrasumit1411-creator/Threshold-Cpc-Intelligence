import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from engine import load,normalize,aggregate,recommend
st.set_page_config(page_title='TCPC | Pastel Intelligence Studio',page_icon='◆',layout='wide',initial_sidebar_state='expanded')
st.markdown("""<style>
:root {color-scheme: light;}
.stApp {background:linear-gradient(145deg,#fffaf7 0%,#f3f7ff 55%,#f4fff9 100%);color:#263449!important;font-family:Inter,-apple-system,BlinkMacSystemFont,Segoe UI,sans-serif;}
[data-testid="stSidebar"] {background:#f6f0ff!important;border-right:1px solid #e3d9f4;}
[data-testid="stSidebar"] * {color:#29344b!important;}
h1,h2,h3,h4,p,span,label,small,div[data-testid="stMarkdownContainer"] {color:#29344b;}
h1,h2,h3 {color:#24344d!important;letter-spacing:-.025em;font-weight:800!important;}
[data-testid="stWidgetLabel"] p, [data-testid="stWidgetLabel"] label {color:#34445d!important;font-weight:650!important;}
[data-testid="stMetric"] {background:#ffffff!important;border:1px solid #e7dff1;border-radius:20px;padding:19px;box-shadow:0 9px 26px #adb5d72a;}
[data-testid="stMetricLabel"] p {color:#596981!important;font-weight:700!important;}
[data-testid="stMetricValue"] {color:#356a83!important;}
[data-testid="stMetricDelta"] {color:#277f70!important;}
.stButton button[kind="primary"], .stDownloadButton button {background:#c5e9df!important;color:#204b48!important;border:1px solid #9ed3c4!important;border-radius:12px!important;font-weight:750!important;}
.stButton button:hover,.stDownloadButton button:hover {border-color:#6faeaa!important;background:#b4e2d7!important;}
[data-testid="stFileUploader"] {background:#fff;border:1px dashed #b8c8e4;border-radius:18px;padding:10px;}
[data-testid="stDataFrame"] {background:#fff;border:1px solid #e0e4f0;border-radius:15px;overflow:hidden;}
[data-testid="stAlert"] {border-radius:15px;}
[data-baseweb="tab-list"] {background:#fff;border:1px solid #e4e4ef;border-radius:15px;padding:5px;gap:6px;}
button[data-baseweb="tab"] {border-radius:10px;color:#465570!important;font-weight:700;}
button[data-baseweb="tab"][aria-selected="true"] {background:#e6dcfa!important;color:#46336e!important;}
[data-baseweb="select"] > div,[data-baseweb="input"] > div {background:#fff!important;border-color:#d7ddec!important;color:#263449!important;}
[data-baseweb="select"] span,[data-baseweb="input"] input {color:#263449!important;}
[data-testid="stSlider"] p {color:#29344b!important;}
.hero {padding:30px 36px;border:1px solid #dfd9ee;border-radius:24px;background:linear-gradient(112deg,#f1e5ff,#e3f3ff 57%,#ddf7e9);margin-bottom:24px;box-shadow:0 12px 34px #b7b2d52a;}
.hero h1 {font-size:clamp(2rem,4vw,3.2rem);margin:.3rem 0!important;color:#27344f!important;}
.eyebrow {color:#6c5797!important;letter-spacing:.15em;font-size:12px;font-weight:850;}
.subtitle {color:#4c617b!important;font-size:16px;font-weight:550;}
hr {border-color:#e1ddeb!important;}


/* Openhub-inspired original design system: restrained SaaS layout */
.stApp {background:#f8f9fc!important;}
.block-container {max-width:1450px;padding-top:1.6rem;padding-bottom:4rem;}
[data-testid="stSidebar"] {background:#ffffff!important;border-right:1px solid #e9edf3!important;}
[data-testid="stSidebar"] > div:first-child {padding-top:1.5rem;}
[data-testid="stSidebar"] h2,[data-testid="stSidebar"] h3 {font-size:1.2rem!important;}
[data-testid="stMetric"] {border:1px solid #e9edf2!important;border-radius:16px!important;box-shadow:0 4px 18px #20304b0b!important;min-height:128px;}
[data-testid="stMetricValue"] {font-size:clamp(1.4rem,2vw,2.15rem)!important;color:#1c2c45!important;letter-spacing:-.035em;}
[data-testid="stMetricLabel"] p {color:#607087!important;font-size:.88rem!important;}
[data-baseweb="tab-list"] {background:transparent!important;border:0!important;border-bottom:1px solid #e4e9f1!important;border-radius:0!important;gap:1rem!important;}
button[data-baseweb="tab"] {background:transparent!important;padding:12px 16px!important;}
button[data-baseweb="tab"][aria-selected="true"] {background:#f0f4ff!important;color:#3e58a3!important;border-radius:10px!important;}
.hero {background:#fff!important;border:1px solid #e7eaf1!important;border-radius:20px!important;box-shadow:0 5px 28px #2438580b!important;padding:32px 36px!important;position:relative;overflow:hidden;}
.hero:before {content:'';position:absolute;right:-55px;top:-105px;width:340px;height:340px;border-radius:50%;background:radial-gradient(circle,#e6dcff 0%,#eff6ff 48%,transparent 72%);pointer-events:none;}
.hero h1 {position:relative;font-size:clamp(2rem,3.5vw,3rem)!important;letter-spacing:-.055em!important;}
.eyebrow {color:#6676b5!important;position:relative;}
.subtitle {color:#6b7890!important;position:relative;}
.stButton button[kind="primary"],.stDownloadButton button {background:#e6ecff!important;border:1px solid #cbd6fa!important;color:#314e95!important;}
.stButton button:hover,.stDownloadButton button:hover {background:#dbe5ff!important;}
[data-testid="stDataFrame"] {border:1px solid #e6eaf2!important;box-shadow:0 4px 16px #20304b0a;}
[data-testid="stVerticalBlock"] > div:has(> [data-testid="stPlotlyChart"]) {border-radius:16px;}
.stAlert {border-radius:14px!important;}
[data-testid="stFileUploader"] {border:1px dashed #c5d0e8!important;background:#f8faff!important;}


[data-testid="stDataFrame"] {border-radius:16px!important;box-shadow:0 8px 28px #1c2d490c!important;}
[data-testid="stDataFrame"] [role="columnheader"] {background:#f4f7fc!important;color:#35465f!important;font-weight:700!important;}
[data-testid="stPlotlyChart"] {background:white!important;border:1px solid #e8ecf3!important;border-radius:18px!important;padding:12px!important;box-shadow:0 8px 24px #1c2d490a!important;}

</style>""",unsafe_allow_html=True)
def polish_chart(fig, height=370):
 fig.update_layout(height=height,template='plotly_white',paper_bgcolor='#ffffff',plot_bgcolor='#ffffff',font=dict(family='Arial, sans-serif',color='#41516b',size=12),title=dict(font=dict(size=17,color='#24344d')),margin=dict(l=28,r=28,t=68,b=45),legend=dict(orientation='h',yanchor='bottom',y=1.02,x=0,title=None),hoverlabel=dict(bgcolor='#ffffff',font_color='#26344a',bordercolor='#dfe5f1'))
 fig.update_xaxes(showline=False,showgrid=False,zeroline=False,tickfont=dict(color='#718096'))
 fig.update_yaxes(showline=False,gridcolor='#edf1f6',zeroline=False,tickfont=dict(color='#718096'))
 return fig

def show_table(frame, *, height=430):
 columns={}
 for c in frame.columns:
  if c in ('aov','actual_cpc','tcpc','bid','suggested_bid'):
   columns[c]=st.column_config.NumberColumn(c.replace('_',' ').title(),format='%.2f')
  elif c in ('cvr','acos'):
   columns[c]=st.column_config.NumberColumn(c.upper()+' (ratio)',format='%.3f',help='Multiply by 100 to convert to percent')
  elif c=='bid_change_pct':
   columns[c]=st.column_config.NumberColumn('Bid change %',format='%+.1f%%')
  elif c in ('spend','sales'):
   columns[c]=st.column_config.NumberColumn(c.title(),format='%.2f')
  elif c=='action':
   columns[c]=st.column_config.TextColumn('Recommendation')
 if 'action' in frame.columns:
  badge_colors={'Increase':('#d9f5e8','#176a47'),'Decrease':('#ffe1e7','#a42f4b'),'Maintain':('#e2edff','#285b9d'),'Review':('#fff0cf','#91600b')}
  def badge_style(value):
   bg,fg=badge_colors.get(str(value),('#f0f2f5','#536174'))
   return f'background-color: {bg}; color: {fg}; font-weight: 800; border-radius: 8px;'
  styled=frame.style.map(badge_style,subset=['action'])
  st.dataframe(styled,use_container_width=True,hide_index=True,height=height,column_config=columns)
 else:
  st.dataframe(frame,use_container_width=True,hide_index=True,height=height,column_config=columns)

st.markdown('<div class="hero"><div class="eyebrow">TCPC STUDIO  /  AMAZON ADS INTELLIGENCE</div><h1>Your CPC command center</h1><div class="subtitle">One clear view of bids, efficiency and opportunity · TCPC = AOV × CVR × Target ACOS</div></div>',unsafe_allow_html=True)
with st.sidebar:
 st.header('TCPC Studio')
 st.caption('WORKSPACE  /  OPTIMIZATION SETTINGS')
 market=st.selectbox('Marketplace',['United States','India','United Kingdom','Canada','Germany','France','Italy','Spain','Japan','Australia'])
 currency={'United States':'USD','India':'INR','United Kingdom':'GBP','Canada':'CAD','Germany':'EUR','France':'EUR','Italy':'EUR','Spain':'EUR','Japan':'JPY','Australia':'AUD'}[market]
 start=st.date_input('Performance start',value=None);end=st.date_input('Performance end',value=None)
 acos=st.slider('Target ACOS (%)',5,80,25,1)/100
 limit=st.slider('Max bid change (%)',5,50,20,5)/100
 upload=st.file_uploader('Amazon Ads bulk workbook',type=['xlsx'])
 st.caption('All calculations advisory. No bid changes are applied.')
if not upload:
 st.info('Upload your Amazon Ads bulk workbook to unlock the dashboard. This release includes a working TCPC view, not just file inventory.')
 st.stop()
if not start or not end or start>end:
 st.warning('Select valid performance start and end dates before viewing recommendations.');st.stop()
try:sheets=load(upload.getvalue())
except Exception as e:st.error(f'Unable to read workbook: {e}');st.stop()
if 'Sponsored Products Campaigns' not in sheets:st.error('Sponsored Products Campaigns sheet missing.');st.stop()
sp=normalize(sheets['Sponsored Products Campaigns'],'SP')
# Each entity represents a separate reporting grain. Only campaign rows are used for account/portfolio totals.
camp=sp[sp.entity.eq('Campaign')].copy()
kw=sp[sp.entity.isin(['Keyword','Product Targeting'])].copy()
placements=sp[sp.entity.eq('Bidding Adjustment')].copy()
account=recommend(aggregate(camp,['family']),acos)
portfolio=recommend(aggregate(camp,['portfolio']),acos)
keywords=recommend(aggregate(kw,['campaign_id','campaign_name','portfolio','entity','keyword','keyword_id','target_id']),acos)
if not keywords.empty:
 bids=kw.groupby(['campaign_id','campaign_name','portfolio','entity','keyword','keyword_id','target_id'],dropna=False)['bid'].first().reset_index()
 keywords=keywords.merge(bids,on=['campaign_id','campaign_name','portfolio','entity','keyword','keyword_id','target_id'],how='left')
 keywords['suggested_bid']=keywords['bid']
 valid=keywords['tcpc'].notna()&keywords['bid'].gt(0)&keywords['orders'].gt(0)
 keywords.loc[valid,'suggested_bid']=keywords.loc[valid,'tcpc'].clip(lower=keywords.loc[valid,'bid']*(1-limit),upper=keywords.loc[valid,'bid']*(1+limit))
 keywords['bid_change_pct']=(keywords['suggested_bid']/keywords['bid']-1)*100
 keywords['action']='Review'
 keywords.loc[valid&keywords.bid_change_pct.gt(2),'action']='Increase'
 keywords.loc[valid&keywords.bid_change_pct.lt(-2),'action']='Decrease'
 keywords.loc[valid&keywords.bid_change_pct.between(-2,2),'action']='Maintain'
 keywords['explanation']='AOV × CVR × Target ACOS; capped change vs current bid. No orders = review, not zero bid.'
 if keywords['keyword'].eq('').any():keywords.loc[keywords.keyword.eq(''),'keyword']='(product target: '+keywords.loc[keywords.keyword.eq(''),'target_id'].astype(str)+')'
portfolio_names=sorted(portfolio.portfolio.unique()) if not portfolio.empty else []
with st.sidebar:
 selected=st.multiselect('Portfolio filter',portfolio_names,default=portfolio_names)
 if selected:
  portfolio=portfolio[portfolio.portfolio.isin(selected)]
  keywords=keywords[keywords.portfolio.isin(selected)]
tabs=st.tabs(['◈ Overview','▦ Portfolios','⌁ Keywords & Targets','⬡ Products & Placements','⇩ Data Quality'])
with tabs[0]:
 st.subheader('Performance overview')
 st.caption('Explore how average order value and conversion rate translate into an ACOS-aligned click ceiling.')
 if account.empty:st.warning('No campaign-level performance available.')
 else:
  a=account.iloc[0];c1,c2,c3,c4=st.columns(4)
  c1.metric('Spend',f'{currency} {a.spend:,.0f}')
  c2.metric('Attributed sales',f'{currency} {a.sales:,.0f}')
  c3.metric('Actual CPC',f'{currency} {a.actual_cpc:,.2f}')
  c4.metric('Target CPC',f'{currency} {a.tcpc:,.2f}' if pd.notna(a.tcpc) else 'N/A')
  st.markdown('### The TCPC equation')
  st.latex(r'\mathrm{TCPC}=\mathrm{AOV}\times\mathrm{CVR}\times\mathrm{Target\ ACOS}')
  x1,x2,x3,x4=st.columns(4)
  x1.metric('Average order value',f'{currency} {a.aov:,.2f}' if pd.notna(a.aov) else 'N/A')
  x2.metric('Conversion rate',f'{a.cvr:.2%}' if pd.notna(a.cvr) else 'N/A')
  x3.metric('Target ACOS',f'{acos:.0%}')
  x4.metric('Calculated TCPC',f'{currency} {a.tcpc:,.2f}' if pd.notna(a.tcpc) else 'N/A')
  st.caption(f'ACOS target: {acos:.0%} · Reporting window: {start} to {end} · Sponsored Products campaign grain only')
 if not portfolio.empty:
  fig=px.bar(portfolio.sort_values('spend',ascending=False).head(12),x='portfolio',y=['spend','sales'],barmode='group',title='Portfolio spend vs attributed sales',color_discrete_sequence=['#8bcfc4','#b9a4e8'])
  fig.update_layout(font_color='#25334a',title_font_size=18,margin=dict(l=20,r=20,t=60,b=20),template='plotly_white',paper_bgcolor='rgba(0,0,0,0)',plot_bgcolor='rgba(0,0,0,0)',xaxis_title='',yaxis_title=currency,legend_title='')
  st.plotly_chart(polish_chart(fig),use_container_width=True)
  if portfolio.tcpc.notna().any():
   scatter=px.scatter(portfolio.dropna(subset=['tcpc','actual_cpc']),x='actual_cpc',y='tcpc',size='clicks',color='portfolio',hover_name='portfolio',title='CPC opportunity map · actual vs threshold',color_discrete_sequence=['#9dcce8','#b8a5e6','#8fd6c4','#f0b5c4','#efcf8d'])
   scatter.update_layout(margin=dict(l=20,r=20,t=60,b=20),template='plotly_white',paper_bgcolor='rgba(0,0,0,0)',plot_bgcolor='rgba(0,0,0,0)',font_color='#29344b',xaxis_title='Actual CPC',yaxis_title='Threshold CPC')
   st.plotly_chart(polish_chart(scatter,410),use_container_width=True)
with tabs[1]:
 st.subheader('Portfolio intelligence')
 st.caption('Adjust Target ACOS in the sidebar to instantly simulate CPC ceilings for every portfolio.')
 st.caption('Aggregated only from Sponsored Products Campaign entity rows. No cross-sheet double counting.')
 if not portfolio.empty:
  show_table(portfolio[['portfolio','clicks','spend','sales','orders','aov','cvr','actual_cpc','acos','tcpc','confidence','status']])
  st.download_button('Export portfolio TCPC',portfolio.to_csv(index=False).encode('utf-8-sig'),'portfolio_tcpc.csv','text/csv')
with tabs[2]:
 st.subheader('Keyword & product-targeting recommendations')
 st.warning('Bid suggestions are exploratory, based on constant historical sales per click. Amazon auction CPC and actual bid are different. Review manually before changes.')
 if not keywords.empty:
  actions=st.multiselect('Action',sorted(keywords.action.unique()),default=sorted(keywords.action.unique()))
  shown=keywords[keywords.action.isin(actions)]
  st.markdown('🟢 **Increase** &nbsp;&nbsp; 🔴 **Decrease** &nbsp;&nbsp; 🔵 **Maintain** &nbsp;&nbsp; 🟡 **Review**')
  show_table(shown[['portfolio','campaign_name','entity','keyword','clicks','orders','spend','sales','actual_cpc','aov','cvr','bid','tcpc','suggested_bid','bid_change_pct','action','confidence','status']])
  st.download_button('Export keyword recommendations',shown.to_csv(index=False).encode('utf-8-sig'),'keyword_tcpc.csv','text/csv')
with tabs[3]:
 st.subheader('Product & placement intelligence')
 st.info('Product Ad rows identify advertised ASINs, but direct ASIN-attributed sales are not guaranteed. Product TCPC is withheld until an Advertised Product performance report is supplied.')
 if 'asin' in sp:
  ads=sp[sp.entity.eq('Product Ad')]
  st.metric('Product Ad records',len(ads))
  show_table(ads[['campaign_id','asin','state']].head(100))
 st.caption(f'Placement adjustment rows detected: {len(placements)}. These are not combined with campaign totals.')
with tabs[4]:
 st.subheader('Data integrity & methodology')
 st.markdown('**TCPC = AOV × CVR × Target ACOS**, where AOV = attributed sales ÷ purchases and CVR = purchases ÷ clicks. Actual CPC = spend ÷ clicks. Undefined values remain N/A. Confidence is a simple volume indicator (High ≥200 clicks and ≥20 orders; Medium ≥50 clicks and ≥5 orders).')
 st.warning('Account and portfolio totals use Sponsored Products campaign rows only. Sponsored Brands and Display remain outside these totals. Portfolio assignment on keyword rows may be incomplete; unassigned targets are not automatically attributed to a portfolio.')
 show_table(pd.DataFrame([{'Entity':'Campaign','Rows':len(camp)},{'Entity':'Keyword / Product Targeting','Rows':len(kw)},{'Entity':'Placement adjustment','Rows':len(placements)},{'Entity':'Product Ad','Rows':len(sp[sp.entity.eq('Product Ad')])}]))
 st.caption('No backend storage or API writes. Uploaded data is held in Streamlit session memory.')
