from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

fig, ax = plt.subplots(figsize=(10, 8.4))
ax.set_xlim(0, 10); ax.set_ylim(0, 10.4); ax.axis('off')

def box(x,y,w,h,text,fc='#F1F5F9',ec='#64748B',fs=10):
    ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle='round,pad=0.035,rounding_size=0.09',facecolor=fc,edgecolor=ec,linewidth=1.15))
    ax.text(x,y,text,ha='center',va='center',fontsize=fs,color='#172B3B',linespacing=1.3)

def arrow(x1,y1,x2,y2):
    ax.annotate('',xy=(x2,y2),xytext=(x1,y1),arrowprops={'arrowstyle':'-|>','color':'#64748B','lw':1.2,'shrinkA':1,'shrinkB':1})

box(5,9.75,5.5,.75,'RAND HRS Longitudinal File 2022 (V1)\n45,234 original records')
box(5,8.65,5.5,.8,'2012 baseline cohort: one chronic condition\n4,653 participants; 19 baseline predictors')
arrow(5,9.37,5,9.05)
box(5,7.5,5.5,.8,'Four-year outcome definition (2014 or 2016)\n3,964 known outcomes; 689 unknown')
arrow(5,8.25,5,7.9)
ax.plot([2.5,7.5],[6.85,6.85],color='#64748B',lw=1.2); ax.plot([5,5],[7.1,6.85],color='#64748B',lw=1.2)
arrow(2.5,6.85,2.5,6.48); arrow(7.5,6.85,7.5,6.48)
box(2.5,6.1,4.45,.74,'Prediction (RQ1)\nKnown outcomes only (n = 3,964)','#DBEAFE','#4775A2')
box(7.5,6.1,4.45,.74,'Association and robustness (RQ2)\nBaseline cohort (n = 4,653)','#DCFCE7','#43856A')
for y,t in [(4.95,'Stratified 70/15/15 split\nTrain 2,774 | Validation 595 | Test 595'),(3.7,'Training: fold-specific preprocessing\n5-fold CV and grid search\nDummy, Logistic Regression, RF, XGBoost'),(2.35,'Validation: model selection by ROC-AUC\nPermutation importance; exploratory threshold'),(1.0,'Held-out test: performance, calibration,\npaired bootstrap CIs and error analysis')]:
    box(2.5,y,4.45,1.0,t,'#EFF6FF','#7795B6',9.5)
for y,t in [(4.95,'Attrition analysis\nKnown versus unknown outcomes'),(3.7,'Primary unweighted logistic regression\nComplete cases (n = 3,698)\nAdjusted ORs, 95% CIs and p-values'),(2.35,'Exploratory survey-weighted analysis\nSame-sample comparison (n = 3,426)'),(1.0,'Mortality-related composite outcome\nSensitivity analysis, including exclusion\nof baseline-year deaths')]:
    box(7.5,y,4.45,1.0,t,'#F0FDF4','#7DA68F',9.5)
for x in (2.5,7.5):
    for a,b in [(5.73,5.45),(4.45,4.2),(3.2,2.85),(1.85,1.5)]:arrow(x,a,x,b)
fig.tight_layout(pad=.35)
output_dir = Path(__file__).resolve().parent.parent / 'figures'
output_dir.mkdir(exist_ok=True)
fig.savefig(output_dir/'methodology_pipeline.png',dpi=300,bbox_inches='tight',facecolor='white')
plt.close(fig)
