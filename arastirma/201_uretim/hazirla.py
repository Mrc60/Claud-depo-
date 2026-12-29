# kaynaklari /tmp/201/k altina gri ve kenarlari kirpilmis kopyalar
import glob,os
from PIL import Image,ImageOps
import numpy as np
Image.MAX_IMAGE_PIXELS=None
A1='/tmp/a201/paket/';A2='/tmp/a202/paket/';B='assets/belgeler/'
M={'pasa_suud':('/tmp/a204/paket/p01_pasa_suud.jpg',(.02,.02,.97,.985)),'pasa_grup':('/tmp/a204/paket/p02_pasa_grup.jpg',(.01,.01,.99,.97)),
'pasa_bayram':(A2+'m005_pasa_bayram.jpg',(0,.10,1,1)),'medine_sur':(A2+'m009_medine_sur.jpg',(0,0,1,1)),'medine_genel':(A2+'m020_medine_genel.jpg',(0,0,1,.97)),
'kubbe':(A2+'m023_kubbe_minare.jpg',(.05,.03,.95,.97)),'mescid1908':(A2+'m025_mescid_1908.jpg',(0,0,1,1)),'mescid_dis':(A2+'m026_mescid_dis_a.jpg',(0,0,1,1)),
'mescid_ic':(A2+'m027_mescid_ic.jpg',(.01,.01,.99,.95)),'gar':(A2+'m034_gar_vagon.jpg',(.03,.05,.97,.95)),'selam':(A2+'m035_bab_selam.jpg',(.05,.03,.95,.97)),
'mahmal':(A2+'m037_mahmal.jpg',(.05,.04,.95,.96)),'hicaz_deve':(A2+'m046_hicaz_kuvvet_a.jpg',(0,0,1,1)),'serif':(A2+'m052_serif_a.jpg',(.02,.02,.98,.98)),
'agamemnon':(A2+'m060_agamemnon.jpg',(.02,.02,.98,.92)),'subay_kudus':(A2+'m075_izzet_kudus.jpg',(.01,.01,.99,.99)),'seyyar':(A2+'m088_turk_seyyar.jpg',(.02,.02,.98,.85)),
'yenbu_deve':(A2+'m094_yenbu_deve.jpg',(.04,0,.93,.94)),'yenbu_liman':(A2+'m098_yenbu_liman.jpg',(0,0,1,.94)),'yarali':(A2+'m114_yarali_col.jpg',(.09,.12,.87,.74)),
'izzet':(A1+'r_izzet.jpg',(.04,.03,.96,.88)),'medina1916':(A1+'r_medina1916.jpg',(0,.02,.9,1)),'hilal':('/tmp/a203/paket/n16_hilaliahmer.jpg',(.01,.01,.99,.98)),
'vahdettin1':(B+'118_portre_sebah.jpg',(0,0,1,1)),'vahdettin2':(B+'118_fayton.jpg',(.01,.01,.99,.99)),'asker':(B+'172_osmanli_asker_bain.jpg',(.04,.06,.95,.85)),
'geri':(B+'172_osmanli_geri_hizmet_1917.jpg',(0,0,1,1)),'esir_kudus':(B+'191_kudus_esir_b.jpg',(.05,.05,.92,.95)),'esir_cenin':(B+'191_cenin_esirler.jpg',(0,.1,.97,.95))}
L={'medina1916':'38153','kubbe':'38161','selam':'38160','mahmal':'38159','gar':'38157'}
if __name__=='__main__':
    for k,(f,c) in M.items():
        t='/tmp/201/loc/%s.tif'%L.get(k,'x')
        if os.path.exists(t) and os.path.getsize(t)>1e6:
            try: i=Image.open(t).convert('L');f=t
            except Exception as e: print(k,e);i=Image.open(f).convert('L')
        else: i=Image.open(f).convert('L')
        w,h=i.size;i=i.crop((int(c[0]*w),int(c[1]*h),int(c[2]*w),int(c[3]*h)))
        i=ImageOps.autocontrast(i,cutoff=.5) if k in('pasa_suud',) else i
        if max(i.size)>2600:i.thumbnail((2600,2600),Image.LANCZOS)
        i.save('/tmp/201/k/%s.jpg'%k,quality=95);print(k,i.size,os.path.basename(f))
