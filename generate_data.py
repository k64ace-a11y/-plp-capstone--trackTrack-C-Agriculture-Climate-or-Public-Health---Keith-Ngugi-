"""Generate reproducible synthetic Kenya county-month climate and crop data."""
from pathlib import Path
import numpy as np, pandas as pd
ROOT=Path(__file__).resolve().parents[1]
rng=np.random.default_rng(42)
counties=["Baringo","Bomet","Bungoma","Busia","Elgeyo-Marakwet","Embu","Garissa","Homa Bay","Isiolo","Kajiado","Kakamega","Kericho","Kiambu","Kilifi","Kirinyaga","Kisii","Kisumu","Kitui","Kwale","Laikipia","Lamu","Machakos","Makueni","Mandera","Marsabit","Meru","Migori","Mombasa","Murang'a","Nairobi","Nakuru","Nandi","Narok","Nyamira","Nyandarua","Nyeri","Samburu","Siaya","Taita-Taveta","Tana River","Tharaka-Nithi","Trans Nzoia","Turkana","Uasin Gishu","Vihiga","Wajir","West Pokot"]
dates=pd.date_range("2015-01-01","2025-12-01",freq="MS")
factors={c:rng.uniform(.75,1.25) for c in counties}; weather=[]
for i,c in enumerate(counties):
 for d in dates:
  seasonal=1+.55*np.sin((d.month-3)/12*2*np.pi)
  rain=max(0,rng.normal(68*factors[c]*seasonal,22))
  temp=rng.normal(23+(i%8)*.35+3*np.sin((d.month-1)/12*2*np.pi),1.6)
  weather.append([c,d,round(rain,1),round(temp,1),int(rain<35)])
climate=pd.DataFrame(weather,columns=["county","month","rainfall_mm","mean_temp_c","drought_flag"])
crops=[]
bases={"Maize":2.2,"Beans":.85,"Irish Potatoes":8.5}
for x in climate.itertuples(index=False):
 for crop,base in bases.items():
  rain_effect=np.exp(-((x.rainfall_mm-85)/100)**2)
  temp_penalty=max(.45,1-abs(x.mean_temp_c-22)*.025)
  y=max(.15,base*(.55+.55*rain_effect)*temp_penalty*rng.normal(1,.17))
  area=max(60,rng.normal(800 if crop=="Maize" else 420,110))
  crops.append([x.county,x.month,crop,round(area,1),round(y,3),round(y*area,1)])
(ROOT/"data").mkdir(exist_ok=True)
climate.to_csv(ROOT/"data/climate_raw.csv",index=False)
pd.DataFrame(crops,columns=["county","month","crop","area_harvested_ha","yield_t_ha","production_tonnes"]).to_csv(ROOT/"data/crop_production_raw.csv",index=False)
print(f"Generated {len(climate):,} climate rows and {len(crops):,} crop rows.")
