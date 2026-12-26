from PIL import Image,ImageOps
B='assets/yedek/195_'
G=lambda f:Image.open(f).convert('RGB')
def k(ad,f,box=None):
    a=G(f);a=a.crop(box) if box else a
    if a.width<700:a=a.resize((a.width*4,a.height*4),Image.LANCZOS)
    a.save('assets/belgeler/195_s_'+ad+'.jpg',quality=94)
T=B+'helsinki_temas'
k('f4',B+'turk_f4.jpg');k('f5',B+'turk_f5.jpg');k('ford_kissinger',B+'ford_kissinger1974.jpg')
k('kongre_a',B+'kongre_temas2788.jpg',(675,1012,985,1566));k('kongre_b',B+'kongre_temas3993.jpg',(956,108,1274,675));k('kongre_c',B+'kongre_temas2789.jpg',(406,1068,706,1602))
k('bruksel',B+'ford_demirel_temas.jpg',(1035,1140,1320,1646))
k('uydu_a','assets/belgeler/080_uydu1974_916.jpg');k('uydu_b','assets/belgeler/080_uydu1974b_916.jpg')
k('hashas',B+'hashas1988.jpg');k('rg','assets/belgeler/138_rg_1974.jpg');k('ecevit','assets/belgeler/138_ecevit_chp1974.jpg')
k('oval',B+'ford_rockefeller.jpg');k('demirel_a',T+'5735.jpg',(400,30,670,510))
import glob;k('tutanak',sorted(glob.glob('/tmp/k195/pg*.jpg'))[0])
k('incirlik',B+'incirlik1987.jpg');k('helsinki_a',T+'5731.jpg',(397,0,695,530));k('helsinki_b',T+'5732.jpg',(690,0,960,480));k('helsinki_c',T+'5732.jpg',(1285,0,1555,480))
k('carter',B+'carter_ecevit1978.jpg');k('helsinki_fk',B+'helsinki_ford_kissinger.jpg');k('camp',B+'ford_kissinger_camp.jpg')
