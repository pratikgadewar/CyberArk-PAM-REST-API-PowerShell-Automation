"""Generate the offline automation workflow diagram using matplotlib."""
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch,FancyArrowPatch
fig,ax=plt.subplots(figsize=(14,7),dpi=160)
fig.patch.set_facecolor('#F4F8FC')
ax.set(xlim=(0,14),ylim=(0,7)); ax.axis('off')
ax.text(.5,6.46,'PAM metadata automation',fontsize=26,fontweight='bold',color='#17384C',va='center')
ax.text(.5,6.05,'PowerShell workflow • Local REST mock • Synthetic account inventory',fontsize=11,color='#286F7D',va='center')
def card(x,y,w,h,head,body,fill='#FFFFFF',edge='#B7CAD6',fg='#17384C'):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.05,rounding_size=.15',facecolor=fill,edgecolor=edge,linewidth=1.5,zorder=3))
    ax.text(x+w/2,y+h*.68,head,ha='center',va='center',fontsize=14,fontweight='bold',color=fg,zorder=4)
    ax.text(x+w/2,y+h*.30,body,ha='center',va='center',fontsize=10,color=fg,linespacing=1.4,zorder=4)
def arrow(a,b,color='#56778F'):
    ax.add_patch(FancyArrowPatch(a,b,arrowstyle='-|>',mutation_scale=15,color=color,linewidth=1.7,shrinkA=0,shrinkB=0,zorder=2))
card(.5,4.15,3,1.25,'Fictional CSV inputs','Safe and account proposals')
card(3.83,4.15,3,1.25,'PowerShell clients','Validate metadata\nDry run by default')
card(7.16,4.15,3,1.25,'Local REST mock','127.0.0.1 only\nApprove or reject request',fill='#174B5A',edge='#174B5A',fg='#FFFFFF')
card(10.49,4.15,3,1.25,'In-memory registry','Idempotent Safe/account\nmetadata, no secrets')
for x in (3.5,6.83,10.16):arrow((x,4.78),(x+.33,4.78))
card(.65,1.75,5.4,1.4,'Approval & validation','Reject pending requests, missing Safes,\nconflicts and invalid synthetic data.',fill='#E0F0EB',edge='#9DBDB0',fg='#255B55')
card(7.15,1.75,6.2,1.4,'Read-only reports','Fetch metadata, export CSV and summarize inventory.\nPython tests verify the HTTP mock.',fill='#EDF3F8')
arrow((8.65,4.15),(8.65,3.15)); arrow((7.6,4.15),(5.75,3.15),'#418575')
ax.text(.52,.8,'REFERENCE DEMO ONLY',fontsize=12,fontweight='bold',color='#286F7D')
ax.text(.52,.48,'No CyberArk connection, credential retrieval, external API or live account changes.',fontsize=10,color='#506B7D')
plt.subplots_adjust(left=0,right=1,top=1,bottom=0)
fig.savefig(Path(__file__).with_name('automation-workflow.png'),facecolor=fig.get_facecolor())
