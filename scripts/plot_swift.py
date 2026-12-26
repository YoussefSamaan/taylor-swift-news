from pathlib import Path
import json
from collections import Counter
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

root = Path(__file__).resolve().parents[1]
records = json.loads((root / "data/annotated_swift_data.json").read_text())
counts = Counter((item["category"], item["sentiment"]) for item in records)
totals = Counter(item["category"] for item in records)
topics = sorted(totals, key=lambda t: counts[t, "Positive"]/totals[t])
fig, ax = plt.subplots(figsize=(11, 6.4))
fig.subplots_adjust(left=.22, right=.935, top=.725, bottom=.155)
ink = "#142942"
fig.text(.045,.902,"How did coverage of Taylor Swift vary by topic?",size=21,weight="bold",color=ink)
fig.text(.045,.837,f"Sentiment within each topic   /   {len(records)} annotated articles   /   GNews and NewsAPI",size=13,color="#485d71")
offset = [0.]*len(topics)
for label,color,fg in [('Positive','#116964','white'),('Neutral','#dde5ef',ink),('Negative','#a43e38','white')]:
    shares = [100*counts[t,label]/totals[t] for t in topics]
    ax.barh(topics,shares,left=offset,height=.69,color=color,label=label)
    for i,w in enumerate(shares):
        if w>=5:
            ax.text(offset[i]+w/2,i,f"{w:.0f}%",ha="center",va="center",color=fg,size=11,weight="bold")
        offset[i]+=w
assert all(abs(x-100)<1e-6 for x in offset)
ax.set_yticks(range(len(topics)),[f"{t}  ({totals[t]})" for t in topics],fontsize=12)
ax.set_xlim(0,100)
ax.set_ylim(-.5,len(topics)-.5)
ax.xaxis.set_major_formatter(PercentFormatter(decimals=0))
ax.tick_params(length=0,pad=9,colors=ink)
ax.spines[:].set_visible(False)
ax.legend(loc="lower left",bbox_to_anchor=(0,1),ncol=3,frameon=False,fontsize=12,handlelength=1)
fig.text(.045,.034,"Counts in parentheses show the number of articles. Percentages are rounded.",color="#485d71",size=11)
fig.savefig(root/"report/Graphs/sentiment_by_topic.png",dpi=170)
