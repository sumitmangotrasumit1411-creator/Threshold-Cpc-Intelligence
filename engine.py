import io
import pandas as pd

def load(data):
 x=pd.ExcelFile(io.BytesIO(data),engine='openpyxl')
 sheets={}
 for name in ['Sponsored Products Campaigns','Sponsored Brands Campaigns','Sponsored Display Campaigns','Portfolios']:
  if name in x.sheet_names:sheets[name]=pd.read_excel(x,sheet_name=name,dtype=str,keep_default_na=False)
 return sheets

def num(d,c):return pd.to_numeric(d[c].astype(str).str.replace(',','',regex=False),errors='coerce') if c in d else pd.Series(float('nan'),index=d.index)

def normalize(d,source):
 d=d.copy();d['family']=source
 for k,v in {'Clicks':'clicks','Spend':'spend','Sales':'sales','Orders':'orders','Impressions':'impressions','Bid':'bid'}.items():d[v]=num(d,k)
 for k,v in {'Campaign ID':'campaign_id','Portfolio ID':'portfolio_id','Keyword ID':'keyword_id','Product Targeting ID':'target_id','Campaign Name (Informational only)':'campaign_name','Portfolio Name (Informational only)':'portfolio','Keyword Text':'keyword','Match Type':'match_type','Entity':'entity','State':'state','ASIN (Informational only)':'asin'}.items():d[v]=d[k].astype(str).str.strip() if k in d else ''
 if 'Campaign Name' in d:d['campaign_name']=d['campaign_name'].where(d['campaign_name'].ne(''),d['Campaign Name'])
 d['portfolio']=d['portfolio'].replace('', 'Unassigned')
 return d

def aggregate(d,keys):
 if d.empty:return pd.DataFrame()
 t=d.groupby(keys,dropna=False,as_index=False)[['clicks','spend','sales','orders','impressions']].sum(min_count=1)
 t['actual_cpc']=t['spend']/t['clicks'].replace(0,float('nan'))
 t['acos']=t['spend']/t['sales'].replace(0,float('nan'))
 t['roas']=t['sales']/t['spend'].replace(0,float('nan'))
 return t

def recommend(d,target_acos=0.25,limit=0.2):
 t=d.copy()
 if t.empty:return t
 t['target_acos']=target_acos
 t['aov']=t['sales']/t['orders'].where(t['orders']>0,float('nan'))
 t['cvr']=t['orders']/t['clicks'].where(t['clicks']>0,float('nan'))
 t['tcpc']=t['aov']*t['cvr']*target_acos
 t['confidence']='Low'
 t.loc[(t['clicks']>=50)&(t['orders']>=5),'confidence']='Medium'
 t.loc[(t['clicks']>=200)&(t['orders']>=20),'confidence']='High'
 t['status']='Insufficient data'
 t.loc[t['tcpc'].notna()&(t['orders']>0),'status']='Observed estimate'
 return t
