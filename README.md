
# 📊 UAE-Marketing-Campaign-Analysis

Analysing which marketing campaign is providing highest ROI and suitable for future investment 

## 🎯 Project Overview

In this project we are comparing different campaigns to identify which campaign delivers the highest ROI and is most suitable for future investment in the current UAE market scenario. 
We evaluate campaign performance by comparing ROI, Cost Per CLick (CPC) and targeted audience across major UAE channels. 

## 📁 Project Structure 
```
--data/
--images/
--src/
--.gitignore
--README.md
```

## ⚙️ How to run Instructions 

1. cloning repository
`git clone https://github.com/umarkhan-hub/UAE-Marketing-Campaign-Analysis.git`
2. install required Python libraries (pandas,numpy,seaborn)
`pip install pandas numpy matplotlib seaborn`
3. execute the script 
`python src/analysis.py`

## 📈 Key Analysis and visuals 

### 1. Conversion by Campaign type
![Conversion by Campaign Type](images/conversion_by_campaign_type.png)
* **Insight:** Average conversion rates remain highly consistent across all four campaign objectives (**10.32%–10.51%**), with **Consideration (10.51%)** and **Conversion (10.49%)** marginally outperforming **Awareness (10.44%)** and **Retention (10.32%)**. This indicates that campaign type alone does not drastically shift conversion rates, making audience targeting and cost efficiency (**CPC in AED**) the key drivers for optimizing ROI.

### 2.  Conversion by Age group and Campaign type
![Conversion by Age and Campaign Type](images/conversion_by_age_and_campaign.png)
* **Insight:** Comparing different campaign strategies across people of different age group to identify which campaign is suitable for which group of people for us to target suitable audience using specific campaign type to generate higher conversion.

## 💻 Key code snips

```python
## converting income and spend into AED  
df['Income AED'] = (df['Income']*3.67).round(2)
df['AdSpend AED']= (df['AdSpend']*3.67).round(2)
## converting conversion rate and click through rate into percentage
df['Conversion Percentage'] = (df['ConversionRate']*100).round(2)
df['CTR Percentage'] =(df['ClickThroughRate']*100).round(2)
## finding total clicks per campaign and cost per click
df['Total clicks']= (df['ClickThroughRate']*df['WebsiteVisits']).clip(lower=1).round(2)
df['CPC AED']= (df['AdSpend AED']/df['Total clicks']).round(2) 
## chart for Highest conversion percentage by age and campaign type
df['Age Group']= pd.cut(df['Age'],bins=[17,25,35,45,55,70],labels=['18-25','26-35','36-45','46-55','56+'])
age_chart= df.groupby(['Age Group','CampaignType'],observed=False)['Conversion Percentage'].mean().unstack().round(2)
age_chart.plot(kind='bar',figsize=(10,5),edgecolor='black')
## chart for conversion percentage by campaign type
campaign_chart= df.groupby('CampaignType')['Conversion Percentage'].mean().round(2)
bar= plt.bar(campaign_chart.index,campaign_chart.values,edgecolor='black')
```

## 💡 Conclusion

Analysis of 8,000 marketing campaigns shows that **average conversion percentages are consistent across campaign types**, ranging from **10.32% (Retention)** to **10.51% (Consideration)**, with **Conversion (10.49%)** and **Awareness (10.44%)** performing nearly identically. Because top-level conversion rates vary by less than **0.20%** across objectives, optimizing future UAE marketing budgets requires looking deeper at **demographic alignment across age groups (`18–25` to `56+`)** and **acquisition cost efficiency (`CPC in AED`)** rather than relying solely on campaign type.

## 🚀 Future Scope 

* Integrate live campaign performance feeds from Meta Ads and Google Ads APIs for automated tracking.
* Build a Power BI dashboard to monitor monthly conversion rates and CPC (AED) trends across Dubai, Abu Dhabi, and Sharjah.
