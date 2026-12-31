from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt,numpy as np,pandas as pd
from matplotlib.ticker import MaxNLocator
out=Path('Figures');out.mkdir(exist_ok=True)
def read(f,**kw):return pd.read_csv(Path('data') / f'{f}.csv',**kw)
g=read('Contributions',index_col=0);p=read('Omit_2',index_col=0);t=read('Trimming',index_col=0);m=read('Means',index_col=0);s=read('Figure_5_source',header=[0,1],index_col=0);w=read('Matched_35')
assert np.allclose(g.mean(),m['Without INS']) and np.allclose(g.median(),m.Median)
assert np.allclose([(g.sum()-g.loc[i.split('+')].sum())/32 for i in p.index],p)
assert np.allclose([(np.sort(g,axis=0)[i:34-i]).mean(0) for i in t.index],t)
assert np.allclose(s['INS','baseline'],g.mean())
print(100*(1-m['Without INS']/m['All genes']), (p<0).sum(),p[(p<0).all(axis=1)])
ink='#152b3b';blue='#14699a';red='#bf481d';teal='#007d74';purple='#80509a';grey='#96a6b0'
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':7.6,'text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink,'axes.edgecolor':grey,'axes.spines.right':False,'axes.spines.top':False,'axes.linewidth':.55,'xtick.major.size':2,'ytick.major.size':2,'legend.frameon':False,'legend.fontsize':7.2,'pdf.fonttype':42,'svg.fonttype':'none','lines.markersize':4.4})
def start(h,titles,left=.09,b=.21,gap=.32):
 global fig,ax
 fig,ax=plt.subplots(1,len(titles),figsize=(7,h));fig.subplots_adjust(left=left,right=.97,bottom=b,top=.85,wspace=gap)
 for i,(a,title) in enumerate(zip(ax,titles)):
  a.set_title(title,loc='left',fontsize=8.7,weight='bold',pad=9)
  fig.text(a.get_position().x0-.058,.85+8/72/h,chr(97+i),size=11,weight='bold')
  a.axvline(0,color=grey,lw=.7,zorder=0);a.xaxis.set_major_locator(MaxNLocator(5))
 return ax
def save(n):
 for ext in ['pdf','svg','png']:fig.savefig(out/f'Figure_{n}.{ext}',dpi=900 if ext=='png' else 150)
 fig.savefig(f'Figures/check{n}.png',dpi=100);plt.close(fig)
def rows(a,labels):
 a.set(yticks=range(len(labels)),yticklabels=labels,ylim=(len(labels)-.5,-.5));a.spines['left'].set_visible(False);a.tick_params(axis='y',length=0)
def paired(a,x,y,labels,names):
 rows(a,labels)
 for j,(u,v) in enumerate(zip(x,y)):a.plot([u,v],[j,j],color=grey,lw=1)
 for q,c,r,label in zip([x,y],[blue,red],'os',names):a.plot(q,range(len(q)),r,color=c,label=label,mec='white',mew=.4)
 a.legend(loc='upper center',bbox_to_anchor=(.5,-.25),ncol=2,handletextpad=.25,columnspacing=1)
 a.set_xlabel('Mean RNA difference (log units)')
a,b=start(3.32,['RNA differences without INS','All 561 gene-pair omissions'],b=.17,gap=.38)
for z,df in zip(ax,[g,p]):
 z.axhline(0,color=grey,lw=.7);z.scatter(df.S1,df.S2,s=13 if z==a else 5,c=blue,alpha=.9 if z==a else .55,linewidth=0)
 z.set(xlabel='S1 difference (log units)',ylabel='S2 difference (log units)')
for k,x,y in [('FOXO1',-29,5),('PAX6',-26,4),('IAPP',4,-4),('HNF4G',5,3),('MAMLD1',3,4)]:a.annotate(k,tuple(g.loc[k].iloc[:2]),xytext=(x,y),textcoords='offset points',fontsize=7,style='italic')
for j,(k,v) in enumerate(p[(p.S1<0)&(p.S2<0)].iterrows()):
 xy=tuple(v.iloc[:2]);b.scatter(*xy,s=15,c=red);b.annotate(k.replace('+',' + '),xy,xytext=(.019,.004-j*.009),arrowprops=dict(arrowstyle='-',lw=.6,color=red),fontsize=7,style='italic')
b.set_ylim(-.009,.063);save(3)
a,b=start(2.84,['β-like cells versus each reference','After excluding INS'],left=.117,b=.31,gap=.56)
u=read('Summary').query("method=='adjusted'");v=read('After_INS_one_more',index_col=0)
paired(a,u.full,u.no_INS,u.day+'  '+u.reference,['35 genes','Without INS'])
q=pd.concat([g.mean().to_frame().T.rename(index={0:'None'}),v.loc[['IAPP','PAX6','FOXO1']]])
paired(b,q.D32,q.D39,q.index,['Day 32','Day 39']);b.set_ylabel('Also omitted',labelpad=2);save(4)
a,b=start(3.14,['Mean after gene omission','Trimming after INS exclusion'],b=.29,gap=.38)
paired(a,g.mean(),m['Without three'],g.columns,['INS','INS, FOXO1 and IAPP'])
b.axhline(0,color=grey,lw=.7)
for k,c,r in zip(g.columns,[blue,red,purple,teal],'os^D'):b.plot(t.index[:7],t[k][:7],marker=r,c=c,label=k,lw=1,ms=3.5)
b.set(xlabel='Genes removed from each tail',ylabel='Mean RNA difference (log units)',xticks=range(7));b.legend(ncol=4,loc='upper center',bbox_to_anchor=(.5,-.25),columnspacing=.65,handlelength=1);save(5)
start(3.35,['INS','INS + IAPP','INS + IAPP + FOXO1'],left=.1,b=.27,gap=.24)
for j,(a,k) in enumerate(zip(ax,['INS','INS+IAPP','INS+FOXO1+IAPP'])):
 rows(a,g.columns if not j else ['']*4);a.set(xlim=(-.063,.067),xticks=[-.05,0,.05])
 for i,(sc,c,r,label) in enumerate(zip(['baseline','minus_fixed','minus_rebin'],[blue,red,teal],'os^',['All RNA','Without INS, fixed tertiles','Without INS, recalculated tertiles'])):
  y=np.arange(4)+(i-1)*.21;x=s[k,sc];a.hlines(y,0,x,color=c,lw=.85);a.plot(x,y,r,c=c,label=label)
ax[1].set_xlabel('Mean RNA difference (log units)');fig.legend(*ax[0].get_legend_handles_labels(),loc='lower center',ncol=3);save(6)
def block(ref,d):return w[(w.comparator==ref)&(w.window_bp==d)].set_index('gene')
refs=['pool','C0','C4'];order=block('pool',2000).RNA_joint.sort_values(ascending=False).index
fig,ax=plt.subplots(1,3,figsize=(7,6.96));fig.subplots_adjust(left=.118,right=.99,top=.912,bottom=.078,wspace=.12)
for i,(a,key,d,lim,name) in enumerate(zip(ax,['RNA_joint','ATAC_joint_pp','ATAC_joint_pp'],[2000,1000,2000],[.3,6,6],['RNA','ATAC   ±1 kb','ATAC   ±2 kb'])):
 z=np.array([block(r,d).loc[order,key] for r in refs]).T
 a.imshow(z,cmap='RdBu_r',vmin=-lim,vmax=lim,aspect='auto',interpolation='none')
 a.set(xticks=range(3),xticklabels=['Pooled','C0','C4'],yticks=range(35),yticklabels=order if not i else ['']*35);a.xaxis.tick_top();a.tick_params(length=0,pad=3,labelsize=7.1)
 for l in a.get_yticklabels():l.set_fontstyle('italic')
 a.set_title('abc'[i]+'    '+name,loc='left',weight='bold',size=9.5,pad=7)
 for (y,x),n in np.ndenumerate(z):
  label=f'{n:+.3f}' if not i else f'{n:+.2f}'
  if float(label)==0:label=f'{n:+.4f}'
  a.text(x,y,label.replace('-','−'),ha='center',va='center',size=6.65,color='white' if abs(n)>.59*lim else ink)
 for y in np.arange(4.5,34,5):a.axhline(y,c='white',lw=.7)
 for sp in a.spines.values():sp.set_visible(False)
 a.set_xlabel('Log units' if i==0 else 'Percentage points')
fig.text(.12,.017,'Lower in C2',color='#18578c',weight='bold');fig.text(.53,.017,'C2 minus reference',ha='center');fig.text(.99,.017,'Higher in C2',color='#9e1530',ha='right',weight='bold');save(7)
a,b=start(3.03,['RNA differences without INS','RNA–ATAC sign agreement'],b=.32,gap=.58)
paired(a,g.mean(),g.median(),g.columns,['Mean','Median'])
ls=[];counts=[]
for r in ['C0','C4','pool']:
 for d in [1000,2000]:
  z=block(r,d);x=z.RNA_raw*z.ATAC_raw_pp>0;y=z.RNA_joint*z.ATAC_joint_pp>0
  counts.append([(x&y).sum(),(~x&y).sum(),(x&~y).sum(),(~x&~y).sum()]);ls.append(f'{r.title()} ±{d//1000} kb')
print(counts);assert counts[-1]==[13,13,6,3]
rows(b,ls);left=np.zeros(6)
for j,(vals,c,label) in enumerate(zip(np.array(counts).T,[teal,'#96d3be','#ed9964','#d0dce6'],['Kept','Gained','Lost','Opposite'])):
 b.barh(range(6),vals,left=left,color=c,label=label,height=.74)
 for y,n in enumerate(vals):
  if n:b.text(left[y]+n/2,y,str(n),ha='center',va='center',color=ink if j else 'white')
 left+=vals
b.set(xlabel='Number of genes',xlim=(0,35),xticks=range(0,36,5));b.legend(ncol=2,loc='upper center',bbox_to_anchor=(.5,-.24),columnspacing=1);save(8)
