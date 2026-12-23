import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

class RetailAnalyzer:
             Required_cols = ["Date","product","category","price","Quantity sold","Total sales"]

def __init__(self):
    self.df = None
    self.filtered_df = None
    self.metrics = {}

def load_data(self,file_path):
             
    file_path = file_path.strip().strip('"').strip("")

if not file_path.lower().endswith(".csv"):
     print ("Error: sirf.csv file allowed")
     return False
df = pd.read_csv(file_path)

for col in self.Required_cols:
    if col not in df.columns:
     print("missing column:",col)
     return False

for i,row in df.iterrows():
    if row[self.Required_cols].isna().any():
     print(f"Row{i} mai missing value")
     for col in ["price","quantity sold","Total sales"]:
      df[col] = pd.to_numeric(df[col],errors="coerce")
                     
df["Total sales"] = df["Total sales"].fillna(df["price"]*df["Quentity sold"])
                     
df= df.dropna().query("price > 0 and 'Quentity sold' > 0").copy()

df["Revenue_per_unit"] = np.where(df["Quentity sold"]>0, df["Total sales"]/df["Quentity sold"],0)

self.df = df
self.filtered_df = df.copy()
print("data is loaded! totsl rows:",len(df))
return True

def calulate_metrics(self):
     d=self.filtered_df
     sales = np.arry(d["Total sales"],dtype=flot)

total_sales = float(np.sum(sales))
avg_sales=float(np.mean(sales))
top_product=d.groupby("product")["Total sales"].sum().idxmax()

        #rate
daily = d.groupby("Date")["Total sales"].sum().short_index().to_numpy(dtupe=flot)
if len(daily) >1:
      growths = []
for i in range(1, len(daily)):
     if daily[i-1] !=0:
        growths.append((daily[i] -daily[i-1])/daily[i-1]*100)
     growth = float(np.mean(growths))
else:
                growth=0.0

                return{"total_sales":total_sales,
                       "avg_sales":avg_sales,
                       "top_product": top_product,
                       "growth":growth,}

def filter_data(self,condition):
             d = self.df.copy()
             if condition.get("category"):
                 d=d[d["category"].str.lower() == condition["category"].lower()]
                 if condition.get("start_date"):
                     d=d[d["Date"] >= pd.to_datetime(condition["start-date"])]
                     if condition.get("end_date"):
                         d = d[d["Date"] <=pd.to_datetime(condition["end_date"])]

self.filterd_df=d
return d
        #display

def display_sales(self):
  m = self.calculate_metrics()
  print("\n --sales--")
  print("Total sales :",round(m["total_sales"],2))
  print("avg sales :",round(m["avg_sales"],2))
  print("Top product :", m["top_ptoduct"])
  print("Growth(%) :",round(m["growth"],2))

        #graph
def visualize(self):
     os.makedirs("charts",exist_ok=True)
     d=self.filtered_df

 cat_sales = d.groupby("category",as_index=False)["Total sales"].sum()
 sns.barplot(data=cat_sales, x="category",y="total sales")
 plt.title("sales by category")
 plt.xticks(rotaion=20)
 plt.tight_layour()
 plt.savefig("charts.png")
 plt.close()

 line=d.groupby("Date",as_index=false)["Total sales"].sum().short_valves("Date")
 sns.lineplot(data=line,x="Date",y="Total sales",marker="0")
 plt.title("sales ")
 plt.tight_layout()
 plt.savefig("charts.png")
 plt.close()

 corr = d[["price"."quentity sold","total sales"]].corr()
 sns.heatmap(corr,annot=True, cmap="coolworm")
 plt,title("correlation heatmap")
 plt.tight_layout()
 plt.savefig("charts.png")
 plt.close()

            print("chats saved in 'charts' folder")

    if __name__=="__main__":
 if not os.path.exists("ratail_sales.csv"):
        sample=pd.dataFrame([
                            ["2026-12-01","Mouse","Electronics",25,10,250],
                            ["2026-12-01","Shoes","footwear",80,5,400],
                            ["2026-12-02","Mug","Home",12,20,240],
                            ["2026-12-03","lamp","home",35,6,210],],
                                         columns=["Date","product","category","Quentity sold","Total sales"],)
                        sample.to_csv("retail_sales.csv".index=false)
                        app = retailAnalyzer()
                        path = input("csv file path(Enter= retai_sales.csv):").strip()
                        if app.load_data(path)
                        app.load_display_summry()

                        if input("apply filter?:(y/n)").strip().lower =="y":
                            start = input("start date yyyy-mm-dd:").strip()
                            end = input("end date yyyy-mm-dd:").strip()
                            app.filter_date({"category":cat,"start_date":start,"end_date":end})
                            app.display_sales()

            app.visualize()











                    
