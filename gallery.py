"""Generate deterministic synthetic teaching examples. Run with Python 3.11+."""
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import t
from PIL import Image
import zipfile
root=Path(__file__).resolve().parent
for d in ['plots','data']:(root/d).mkdir(exist_ok=True)
rng=np.random.default_rng(709)
navy,blue,teal,gold,red='#112D48','#4762CE','#008679','#E5A12D','#CE524C'
mpl.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#a7bac6','axes.labelcolor':navy,'xtick.color':navy,'ytick.color':navy,'legend.frameon':False,'pdf.fonttype':42,'axes.prop_cycle':mpl.cycler(color=[teal,blue,red,gold])})
cards=[]
def start(title,field,xlabel,ylabel,desc):
 global fig,a,key
 key='%02d'%(len(cards)+1)
 cards.append((key,title,desc))
 fig=plt.figure(figsize=(7,4.6))
 fig.text(.105,.925,key+'   /   '+field.upper(),color=teal,weight='bold')
 fig.text(.105,.839,title,color=navy,weight='bold',size=18)
 fig.text(.105,.027,'PANKAJ MAHANTA    /    SYNTHETIC DATA',fontsize=8,color='#48617A')
 a=fig.add_axes([.15,.19,.79,.57]);a.set(xlabel=xlabel,ylabel=ylabel)
 a.set_axisbelow(True);a.grid(axis='y',color='#e1e9ee')
def end(header,*cols):
 v=np.column_stack(cols);assert v.shape[1]==len(header.split(',')) and np.isfinite(v).all()
 np.savetxt(root/'data'/(key+'.csv'),v,delimiter=',',header=header,comments='',fmt='%.12g')
 for ext in ['pdf','png']:fig.savefig(root/'plots'/(key+'.'+ext),dpi=300)
 plt.close(fig)
start('Deep-ocean isotope records','Palaeoceanography','Age (Ma)','', 'Aligned records with younger ages on the left. The band marks an illustrative interval.')
x=np.linspace(0,25,251);y=2.6-.055*x+.21*np.cos(2*x)+rng.normal(0,.06,len(x));z=.5+.25*np.sin(x)+.09*np.cos(4*x)
a.set_position([.15,.19,.79,.26]);b=fig.add_axes([.15,.49,.79,.27],sharex=a);b.tick_params(labelbottom=False)
for ax,v,l,c in [(b,y,'δ¹⁸O (‰)',teal),(a,z,'δ¹³C (‰)',blue)]:
 ax.plot(x,v,c=c);ax.set_ylabel(l);ax.axvspan(12,14,color=gold,alpha=.19);ax.set_xlim(0,25)
b.invert_yaxis();end('age_Ma,d18O_permil,d13C_permil',x,y,z)
start('Sensor calibration','Analytical science','Reference concentration (mg/L)','Response (mV)','Least-squares line with a pointwise 95% confidence interval for the mean response.')
x=np.linspace(0,10,38);y=3*x+4+rng.normal(0,3,len(x));p=np.polyval(np.polyfit(x,y,1),x)
h=t.ppf(.975,len(x)-2)*np.sqrt(sum((p-y)**2)/(len(x)-2)*(1/len(x)+(x-x.mean())**2/sum((x-x.mean())**2)))
a.fill_between(x,p-h,p+h,color=blue,alpha=.18);a.scatter(x,y,color=teal,s=23);a.plot(x,p,c=blue);end('reference_mg_L,response_mV,fit,low95,high95',x,y,p,p-h,p+h)
start('Frequency content','Physics','Frequency (Hz)','Amplitude (V)','One-sided FFT of a two-second signal sampled at 512 Hz. Peaks at 35 and 92 Hz.')
x=np.arange(1024)/512;y=np.sin(70*np.pi*x)+.55*np.sin(184*np.pi*x)+rng.normal(0,.28,len(x));f=np.fft.rfftfreq(len(x),1/512);v=abs(np.fft.rfft(y))*2/len(y);v[[0,-1]]/=2
a.plot(f,v);a.set_xlim(0,150)
for q in [35,92]:a.text(q+3,v[q*2]*.9,str(q)+' Hz',color=navy)
end('time_s,voltage_V',x,y)
start('Raman spectra','Spectroscopy','Raman shift (cm⁻¹)','Intensity + offset (a.u.)','Simulated peaks shift between samples. Traces are offset vertically by 1.2 units.')
x=np.linspace(200,1800,800);vs=[]
for i in range(3):
 y=sum(w*np.exp(-.5*((x-m-12*i)/s)**2) for m,s,w in [(450,18,.6),(920,32,1),(1280,20,.5),(1500,45,.28)])+rng.normal(0,.012,len(x));vs.append(y);a.plot(x,y+i*1.2,lw=1.2);a.text(1720,i*1.2+.14,'ABC'[i])
end('shift_cm_inverse,A,B,C',x,*vs)
start('Growth under three conditions','Biology','Time (h)','Optical density at 600 nm','Three illustrative logistic growth curves. Points are noisy readings and lines are generating curves.')
x=np.linspace(0,24,35);vs=[]
for i,k in enumerate([1.4,1.05,.7]):
 y=k/(1+np.exp(-.5*(x-8-2*i)));u=y+rng.normal(0,.024,len(x));vs.append(u);l,=a.plot(x,y,label='ABC'[i]);a.scatter(x,u,s=12,c=l.get_color())
a.legend();end('hours,A,B,C',x,*vs)
start('Tensile response','Engineering','Strain (%)','Stress (MPa)','Illustrative stress–strain curves for three materials up to different terminal strains.')
vs=[]
for i,m in enumerate([6,12,18]):
 x=np.linspace(0,m,130);y=(500-i*95)*(1-np.exp(-x*.95))*(1-.14*(x/m)**5);a.plot(x,y,label='Material '+'ABC'[i],lw=2.5);vs.extend([x,y])
a.legend();end('strain_A,stress_A,strain_B,stress_B,strain_C,stress_C',*vs)
start('Variation across treatments','Statistics','','Response (a.u.)','Violin densities with medians and individual observations. Each group has 50 measurements.')
v=rng.normal([4,6,5,8],[1,1.4,.75,1.3],(50,4));parts=a.violinplot(v,showextrema=False,showmedians=True)
for i,b in enumerate(parts['bodies']):
 b.set_facecolor([teal,blue,red,gold][i]);b.set_alpha(.45);a.scatter(rng.normal(i+1,.052,50),v[:,i],c=navy,s=5,alpha=.52)
a.set_xticks(range(1,5),['Control','Low','Medium','High']);end('control,low,medium,high',*v.T)
start('Sample separation','Multivariate analysis','','','PCA scores from five standardised variables using singular value decomposition. Labels are excluded from fitting.')
g=np.repeat(np.arange(3),40);v=rng.normal(size=(120,5))+np.array([[2,1,0,0,0],[0,0,2,2,1],[-1,-1,0,0,2]])[g]
u,s,w=np.linalg.svd((v-v.mean(0))/v.std(0,ddof=1),full_matrices=False);p=u*s;e=s*s/sum(s*s)*100
for i in range(3):a.scatter(*p[g==i,:2].T,s=24,alpha=.8,label='Group '+str(i))
a.set(xlabel=f'PC1 ({e[0]:.1f}%)',ylabel=f'PC2 ({e[1]:.1f}%)');a.legend(ncol=3,loc='upper center',fontsize=8);a.margins(y=.22);end('group,A,B,C,D,E',g,*v.T)
start('Variable correlations','Data science','','','Pearson correlations for the same five variables as the PCA example.')
c=np.corrcoef(v.T);a.grid(False);im=a.imshow(c,cmap='RdBu_r',vmin=-1,vmax=1,aspect='auto')
for i,j in np.ndindex(c.shape):a.text(j,i,f'{c[i,j]:.2f}',ha='center',va='center',color='white' if abs(c[i,j])>.6 else navy)
a.set_xticks(range(5),list('ABCDE'));a.set_yticks(range(5),list('ABCDE'));fig.colorbar(im,ax=a,label='Pearson r');end('A,B,C,D,E',*v.T)
start('Community composition','Ecology','Sampling station','Relative abundance (%)','Each station totals 100%. The four categories are simulated taxonomic groups.')
x=np.arange(1,11);v=rng.dirichlet([4,3,2,1],10)*100
for i in range(4):a.bar(x,v[:,i],bottom=v[:,:i].sum(1),label='Group '+'ABCD'[i])
a.set_xticks(x);a.set_ylim(0,116);a.legend(ncol=4,fontsize=8,loc='upper center');end('station,A_percent,B_percent,C_percent,D_percent',x,*v.T)
start('Seasonal rainfall','Climate science','Month','Rainfall (mm)','Monthly totals comparing two synthetic years.')
x=np.arange(12);v=np.array([10,20,30,42,110,250,340,310,220,110,20,10])[:,None]*rng.uniform(.7,1.3,(12,2))
for i in range(2):a.bar(x+(i-.5)*.39,v[:,i],width=.37,label='Year '+str(i+1))
a.set_xticks(x,list('JFMAMJJASOND'));a.legend();end('month,year_1_mm,year_2_mm',x+1,*v.T)
start('Classification performance','Machine learning','False positive rate','True positive rate','ROC curves from binary labels and continuous scores. AUC uses trapezoidal integration.')
g=np.repeat([0,1],250);vs=[];a.plot([0,1],[0,1],'--',color='gray')
for i in range(2):
 y=rng.normal(g*(2-i),1);vs.append(y);z=g[np.argsort(-y)];x=np.r_[0,np.cumsum(1-z)/250];p=np.r_[0,np.cumsum(z)/250];area=sum(np.diff(x)*(p[1:]+p[:-1])/2);a.plot(x,p,label=f'Model {i+1}   AUC {area:.2f}')
a.legend(loc='lower right');end('label,score_1,score_2',g,*vs)
start('Effect estimates','Evidence synthesis','Mean difference (a.u.)','','Horizontal intervals show ±1.96 standard errors. The dashed line marks zero effect.')
x=np.arange(6);y=rng.normal(.35,.45,6);s=rng.uniform(.12,.4,6);a.axvline(0,color=red,ls='--');a.errorbar(y,x,xerr=1.96*s,fmt='s',capsize=4,lw=2);a.set_yticks(x,['Study '+str(i+1) for i in x]);a.invert_yaxis();end('study,estimate,SE',x+1,y,s)
start('Wave interference','Applied mathematics','x (m)','y (m)','Snapshot of two radial waves. Colour and contours show combined displacement.')
x=np.linspace(-5,5,121);X,Y=np.meshgrid(x,x);Z=sum(np.cos(4*np.hypot(X-i,Y)) for i in [-2,2]);a.grid(False);im=a.contourf(X,Y,Z,24,cmap='RdBu_r');a.set_aspect('equal');fig.colorbar(im,ax=a,label='Displacement (mm)');end('x_m,y_m,z_mm',X.ravel(),Y.ravel(),Z.ravel())
start('Response surface','Scientific modelling','','','A synthetic response landscape with two positive peaks and one trough.')
a.remove();a=fig.add_axes([.05,.105,.82,.675],projection='3d');Z=2*np.exp(-((X-1)**2+Y**2)/3)+np.exp(-((X+2)**2+(Y+2)**2)/2)-np.exp(-((X+2)**2+(Y-2)**2)/2)
im=a.plot_surface(X,Y,Z,cmap='viridis',linewidth=0);a.set(xlabel='x',ylabel='y');a.view_init(28,-55);fig.colorbar(im,cax=fig.add_axes([.815,.215,.022,.46]),label='Response (a.u.)');end('x,y,response',X.ravel(),Y.ravel(),Z.ravel())
sheet=Image.new('RGB',(1248,1404),'#d8e4eb')
for i,(k,_,_) in enumerate(cards):
 with Image.open(root/'plots'/(k+'.png')) as pic:sheet.paste(pic.resize((406,267)),(8+i%3*414,8+i//3*280))
sheet.save(root/'gallery.png')
with open(root/'README.md','w',encoding='utf8') as out:
 print("""# Scientific Graph Gallery
**Pankaj Mahanta · PhD Research Scholar, IIT Kharagpur**

Fifteen examples of scientific figure design in Python. All measurements are synthetic. These examples illustrate visualisation methods and make no empirical claims.

![Overview of all fifteen figures](gallery.png)

## Explore the figures
Open a title for the full-resolution PNG. Each figure also includes a vector PDF and the input data.

| Figure | Reading guide | Files |
| --- | --- | --- |""",file=out)
 for k,title,desc in cards:print(f'| [{k} · {title}](plots/{k}.png) | {desc} | [PDF](plots/{k}.pdf) · [CSV](data/{k}.csv) |',file=out)
 print("""
## Reproduce the gallery
Use Python 3.11 or newer in a virtual environment. Running the script replaces generated figures, tables and this README. The random seed is 709.

```sh
python -m pip install -r requirements.txt
python gallery.py
```

## Work with me
I prepare scientific figures, automate recurring data analysis and build reproducible Python workflows. [Discuss a project](https://github.com/Pmohanta962/Pmohanta962/issues/new?title=Figure%20enquiry) with a brief description and deadline. Issues are public. Keep confidential data and contact details private.""",file=out)
