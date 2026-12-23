import numpy as np 
import pandas as pd
import matplotlib.pyplot as plt 
import seaborn as sns
df = pd.read_csv("data/marketing_data.csv")
df=df.drop(columns=['AdvertisingPlatform','AdvertisingTool'])

## converting income and spend into AED  
df['Income AED'] = (df['Income']*3.67).round(2)
df['AdSpend AED']= (df['AdSpend']*3.67).round(2)
## converting conversion rate and click through rate into percentage
df['Conversion Percentage'] = (df['ConversionRate']*100).round(2)
df['CTR Percentage'] =(df['ClickThroughRate']*100).round(2)
## finding total clicks per campaign and cost per click
df['Total clicks']= (df['ClickThroughRate']*df['WebsiteVisits']).clip(lower=1).round(2)
df['CPC AED']= (df['AdSpend AED']/df['Total clicks']).round(2) 
summary= df.groupby('CampaignType')[['Conversion Percentage','Income AED','AdSpend AED','CTR Percentage','CPC AED']].mean().round(2)
## chart for Highest conversion percentage by age and camapaign type
df['Age Group']= pd.cut(df['Age'],bins=[16,25,35,45,55,70],labels=['18-25','26-35','36-45','46-55','56+'])
age_chart= df.groupby(['Age Group','CampaignType'],observed=False)['Conversion Percentage'].mean().unstack().round(2)
age_chart.plot(kind='bar',figsize=(10,5),edgecolor='black')
plt.title('Average Conversion Percentage by Age Group and Campaign Type')
plt.ylabel('Conversion Percentage (%)')
plt.xlabel('Age Group')
plt.grid(axis='y',alpha=0.5)
plt.legend(title='Campaign Type',bbox_to_anchor=(1.02,1) ,loc='upper left')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('images/conversion_by_age_and_campaign.png',dpi=300,bbox_inches='tight')
plt.show()
plt.close()
## chart for conversion percentage by campaign type
campaign_chart= df.groupby('CampaignType')['Conversion Percentage'].mean().round(2)
bar= plt.bar(campaign_chart.index,campaign_chart.values,edgecolor='black')
plt.bar_label(bar,fmt='%.2f%%',padding=3)
plt.title('Average Conversion Percentage by Campaign Type')
plt.ylabel('Conversion Percentage (%)')
plt.xlabel('Campaign Name')
plt.xticks(rotation=0)
plt.ylim(0,13)
plt.grid(axis='y',alpha=0.5)
plt.tight_layout()
plt.savefig('images/conversion_by_campaign_type',dpi=300)
plt.show()
