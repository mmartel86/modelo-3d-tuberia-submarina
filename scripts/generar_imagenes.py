import json,numpy as np,matplotlib
matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
S=json.load(open('datos/secciones.json'));R0=118.11/2
cm=LinearSegmentedColormap.from_list('s',[(0,'#2f9e44'),(1/3,'#f2c94c'),(2/3,'#e8590c'),(1,'#a51111')])
ft=np.array([s['ft'] for s in S]);R=np.array([s['r'] for s in S]);TH=np.clip(R0-R,0,24);O=np.array([s['o'] for s in S])
ang=-np.pi+(np.arange(73)%72+.5)/72*2*np.pi
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10})
# 1 vista 3D (corte longitudinal)
fig=plt.figure(figsize=(13,5),dpi=160);ax=fig.add_subplot(projection='3d')
half=np.r_[0:37]
X=np.repeat(ft[:,None],len(half),1);Rh=R[:,half%72];A=ang[half]
ax.plot_surface(X,np.cos(A)*Rh/12,np.sin(A)*Rh/12,facecolors=cm(TH[:,half%72]/24),linewidth=0,antialiased=True,shade=False,rstride=1,cstride=1)
ax.set_box_aspect((5,1,1),zoom=1.35);ax.view_init(38,-62);ax.set_xticks([0,400,800,1200,1600]);ax.set_xticklabels([f'{v} ft' for v in [0,400,800,1200,1600]]);ax.set_yticks([]);ax.set_zticks([]);ax.set_axis_off() if False else None
for w in (ax.xaxis,ax.yaxis,ax.zaxis): w.pane.set_visible(False)
ax.grid(False)
sm=plt.cm.ScalarMappable(cmap=cm,norm=plt.Normalize(0,24));fig.colorbar(sm,ax=ax,shrink=.5,pad=0,label='Espesor (in)')
ax.set_title('Modelo 3D, mitad inferior de la tubería (corte longitudinal)')
plt.tight_layout();plt.savefig('imagenes/modelo_3d.png',bbox_inches='tight');plt.close()
# 2 secciones de ejemplo
idx=[1,int(np.argmin(O)),35]
fig,axs=plt.subplots(1,3,figsize=(12,4.3),dpi=150)
for a,i in zip(axs,idx):
    s=S[i];r=np.r_[s['r'],s['r'][0]];t=np.linspace(0,2*np.pi,200)
    a.fill(R0*np.cos(t),R0*np.sin(t),color='#c9a66b',alpha=.55,label='Sedimento')
    a.fill(np.cos(ang)*r,np.sin(ang)*r,color='#d0ebff',ec='#0b7285',lw=2,label='Área libre')
    a.plot(R0*np.cos(t),R0*np.sin(t),'k--',lw=1,label='Ø nominal 3 m')
    a.set_aspect('equal');a.set_xlim(-65,65);a.set_ylim(-65,65);a.grid(alpha=.3)
    a.set_title(f"Scan {s['s']} · {s['ft']} ft\nObstruido {s['o']}%")
axs[0].legend(loc='lower left',fontsize=8);fig.suptitle('Secciones transversales (pulgadas)')
plt.tight_layout();plt.savefig('imagenes/secciones_ejemplo.png');plt.close()
# 3 perfil
fig,ax=plt.subplots(figsize=(12,3.6),dpi=150)
ax.fill_between(ft,O,10,color='#0b7285',alpha=.12);ax.plot(ft,O,color='#0b7285',lw=2)
ax.scatter(ft,O,c=cm((O-13)/18),s=28,zorder=3,ec='k',lw=.3)
for a0,b0,n in [(20,50,'A'),(730,970,'C'),(1230,1590,'E')]:ax.axvspan(a0,b0,color='#e8590c',alpha=.08);ax.text((a0+b0)/2,32.5,f'Tramo {n}',ha='center',fontsize=9)
ax.set_ylim(10,34);ax.set_xlabel('Distancia (ft)');ax.set_ylabel('% área obstruida');ax.grid(alpha=.3)
ax.set_title('Perfil longitudinal de obstrucción');plt.tight_layout();plt.savefig('imagenes/perfil_obstruccion.png');plt.close()
# 4 desenrollado
fig,ax=plt.subplots(figsize=(12,3.8),dpi=150)
deg=(np.arange(72)+.5)*5-180
im=ax.pcolormesh(ft,deg,TH.T,cmap=cm,vmin=0,vmax=24,shading='nearest')
ax.set_yticks([-180,-90,0,90,180]);ax.set_yticklabels(['Izq.','Abajo','Der.','Arriba','Izq.'])
ax.set_xlabel('Distancia (ft)');ax.set_title('Tubería "desenrollada": espesor de sedimento por posición')
fig.colorbar(im,ax=ax,label='Espesor (in)',pad=.01);plt.tight_layout();plt.savefig('imagenes/mapa_desenrollado.png');plt.close()
