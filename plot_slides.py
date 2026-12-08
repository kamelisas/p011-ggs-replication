# Re-draws the slide charts from the CSV files in results/ (no experiments are run).
# Usage, from the repo folder: python plot_slides.py
import pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":13,"axes.spines.top":False,"axes.spines.right":False})
R="results/"; B="#4C72B0"; O="#E0622C"; G="#B8B8BE"; INK="#121214"
short={"resnet50":"ResNet-50\n(white-box)","densenet121":"DenseNet\n121","inception_v3":"Inc-v3","inception_resnet_v2":"IncRes-v2",
       "vit_base_patch16_224":"ViT-B","pit_b_224":"PiT-B","IncV3Ens3":"Inc-v3\nens3","IncV3Ens4":"Inc-v3\nens4","IncResV2Ens":"IncRes-v2\nens"}
# 1. main chart, 9 models
d=pd.read_csv("results/paper_vs_mine_9models.csv",index_col=0).drop(index="Avg")
x=np.arange(len(d)); w=0.27
fig,ax=plt.subplots(figsize=(12,7.3),dpi=200)
ax.bar(x-w,d["Clean error (mine)"],w,color=G,label="Clean images (error)")
ax.bar(x,d["MI-FGSM (mine)"],w,color=B,label="MI-FGSM")
ax.bar(x+w,d["GGS (mine, mean)"],w,yerr=d["GGS std"],capsize=3,color=O,label="GGS (mean of 3 seeds)")
ax.axvspan(5.5,8.5,color="#F6E3D6",zorder=0); ax.text(7,108,"adversarially trained",ha="center",fontsize=12,color="#8A4A2A")
ax.axvspan(-0.5,0.5,color="#EEEEEE",zorder=0)
ax.set_xticks(x); ax.set_xticklabels([short[i] for i in d.index],fontsize=11.5)
ax.set_ylabel("Attack success rate (%)"); ax.set_ylim(0,115); ax.set_xlim(-0.5,8.5)
ax.legend(loc="upper center",bbox_to_anchor=(0.36,1.0),ncol=3,frameon=False,fontsize=12)
ax.set_title("Transfer from ResNet-50 · ε = 16/255 · 200 images",fontsize=13,color="#5A5A60",loc="left")
plt.tight_layout(); plt.savefig("results/slides_asr_9models.png"); plt.close()
# 2. conditional ASR (avg over 6 models)
c=pd.read_csv(R+"conditional_asr.csv",index_col=0); r=pd.read_csv(R+"results_table.csv",index_col=0)
fig,ax=plt.subplots(figsize=(5.2,4.2),dpi=200)
vals=[[r.loc["Avg","MI-FGSM"],c.loc["Avg","MI-FGSM"]],[r.loc["Avg","GGS (mean of 3 seeds)"],c.loc["Avg","GGS (mean of 3 seeds)"]]]
xx=np.arange(2); 
b1=ax.bar(xx-0.2,[vals[0][0],vals[1][0]],0.38,color=[B,O],alpha=0.45,label="ASR (all images)")
b2=ax.bar(xx+0.2,[vals[0][1],vals[1][1]],0.38,color=[B,O],label="Conditional ASR")
for bars in (b1,b2):
    for bb in bars: ax.text(bb.get_x()+bb.get_width()/2,bb.get_height()+1.5,f"{bb.get_height():.1f}",ha="center",fontsize=12)
ax.set_xticks(xx); ax.set_xticklabels(["MI-FGSM","GGS"]); ax.set_ylim(0,100); ax.set_ylabel("% (avg, 6 models)")
ax.text(0.5,-0.2,"light = all images   ·   dark = only images correct before the attack",transform=ax.transAxes,ha="center",fontsize=10,color="#5A5A60")
plt.tight_layout(); plt.savefig("results/slides_conditional.png"); plt.close()
# 3. JPEG (avg over 6 models)
j=pd.read_csv(R+"jpeg_defence.csv",index_col=0)
fig,ax=plt.subplots(figsize=(5.2,4.2),dpi=200)
b1=ax.bar(xx-0.2,[j.loc["Avg","MI-FGSM"],j.loc["Avg","GGS (seed 0)"]],0.38,color=[B,O],alpha=0.45)
b2=ax.bar(xx+0.2,[j.loc["Avg","MI-FGSM + JPEG"],j.loc["Avg","GGS + JPEG"]],0.38,color=[B,O],hatch="//",edgecolor="white")
for bars in (b1,b2):
    for bb in bars: ax.text(bb.get_x()+bb.get_width()/2,bb.get_height()+1.5,f"{bb.get_height():.1f}",ha="center",fontsize=12)
ax.set_xticks(xx); ax.set_xticklabels(["MI-FGSM","GGS"]); ax.set_ylim(0,100); ax.set_ylabel("ASR % (avg, 6 models)")
ax.text(0.5,-0.2,"light = no defence   ·   striped = JPEG quality 75",transform=ax.transAxes,ha="center",fontsize=10,color="#5A5A60")
plt.tight_layout(); plt.savefig("results/slides_jpeg.png"); plt.close()
# 4. ablation restyled
a=pd.read_csv(R+"ablation_neighbours.csv",index_col=0)
mi=a.loc["MI-FGSM (N=1, zeta=0)"]; a=a.drop(index="MI-FGSM (N=1, zeta=0)"); n=a.index.astype(int)
fig,ax1=plt.subplots(figsize=(5.2,4.2),dpi=200)
ax1.plot(n,a.iloc[:,0],"o-",color=O,lw=2.5,ms=8,label="GGS transfer ASR")
ax1.axhline(mi.iloc[0],color=B,ls=":",lw=2); ax1.text(20,mi.iloc[0]+1.5,f"MI-FGSM {mi.iloc[0]:.1f}%",ha="right",color=B,fontsize=11)
for xi,yi in zip(n,a.iloc[:,0]): ax1.text(xi+(0.9 if xi==1 else 0),yi+(-1.5 if xi==1 else 2.5),f"{yi:.1f}",ha="left" if xi==1 else "center",fontsize=11,color=O)
ax1.text(0.5,-0.27,"line = success   ·   grey bars = run time",transform=ax1.transAxes,ha="center",fontsize=10,color="#5A5A60")
ax1.set_xlabel("Number of test copies N"); ax1.set_ylabel("Avg transfer ASR (%), 5 models",color=O); ax1.set_xticks(n); ax1.set_ylim(20,95)
ax2=ax1.twinx(); ax2.bar(n,a.iloc[:,1],width=1.6,color=G,alpha=0.5,zorder=0); ax2.set_ylabel("Run time (s)",color="#5A5A60"); ax2.set_ylim(0,600)
ax2.spines["right"].set_visible(True); ax1.set_zorder(2); ax1.patch.set_visible(False)
plt.tight_layout(); plt.savefig("results/slides_ablation.png"); plt.close()
print("ok")
