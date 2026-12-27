from PIL import Image
Y='assets/yedek/196_';B='assets/belgeler/'
def k(ad,f,box=None):
    a=Image.open(f).convert('L').convert('RGB');w,h=a.size
    if box:a=a.crop(tuple(int(v*(w,h,w,h)[i]) for i,v in enumerate(box)))
    if a.height<1000:
        o=1100/a.height;a=a.resize((int(a.width*o),1100),Image.LANCZOS)
    a.save(B+'196_s_'+ad+'.jpg',quality=94)
E_=(.02,.025,.98,.965)
k('iki_keci',Y+'k02_kacirilan_iki_keci_1901.jpg',(.01,.01,.98,.985))
k('kayikci',B+'162_galata_gravur.jpg',(.01,.015,.985,.955))
k('beibazar',Y+'k03_kacirilan_teke_beibazar_1901.jpg',E_)
k('bailey',Y+'k06_dr_w_c_bailey.jpg',E_)
k('lule',Y+'k14_tiftik_lulesi.jpg',(.09,.02,.98,.98))
k('kap_rihtim',Y+'kap_rihtim.jpg',(.01,.01,.99,.94))
k('gravur1870',Y+'gravur_1870.jpg',(.07,.04,.95,.9))
k('mimoza',Y+'k13_guney_afrika_mimoza.jpg',(.02,.02,.98,.98))
k('babiali',Y+'babiali.jpg',(.03,.03,.97,.96))
k('elcilik','assets/yedek/ingiliz_elciligi_1836.jpg',(.02,.03,.98,.96))
k('coban',Y+'k01_anadolu_coban_1901.jpg',(.03,.03,.97,.95))
k('kap_gemi',Y+'kap_gemi.jpg',(.22,.095,.76,.80))
k('sampiyon',Y+'k10_port_elizabeth_sampiyon_1897.jpg',(.02,.01,.97,.98))
k('fabrika',Y+'k17_tiftik_fabrikasi_1911.jpg',E_)
k('tezgah',Y+'turk_tezgahi.jpg',(.01,.01,.99,.985))
k('uc_keci',Y+'k12_guney_afrika_uc_keci.jpg',(.02,.03,.97,.94))
k('gravur1868',Y+'k09_gravur_keci_1868.jpg',(.02,.02,.98,.97))
k('tournefort',Y+'tournefort_ankara.jpg',(.04,.05,.955,.95))
