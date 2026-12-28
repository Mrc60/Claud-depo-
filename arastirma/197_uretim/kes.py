from PIL import Image
Y='assets/yedek/197_';B='assets/belgeler/'
def k(ad,f,box=None,renk=False):
    a=Image.open(f).convert('RGB') if renk else Image.open(f).convert('L').convert('RGB');w,h=a.size
    if box:a=a.crop(tuple(int(v*(w,h,w,h)[i]) for i,v in enumerate(box)))
    if a.height<1100:
        o=1200/a.height;a=a.resize((int(a.width*o),1200),Image.LANCZOS)
    a.save(B+'197_s_'+ad+'.jpg',quality=94);print(ad,a.size)
k('esir',Y+'sovyet_esir.jpg',(.02,.02,.98,.98))
k('genc',Y+'hamburg_vagon.jpg',(.70,.20,1,.76))
k('sinir46',Y+'sinir_1946.jpg',(.10,.10,.93,.80))
k('sira',Y+'hamar_1945.jpg',(.05,.05,.50,.86))
k('kamp',Y+'hemer_esir.jpg',(.01,.01,.99,.95))
k('stalin',Y+'stalin_molotov.jpg',(.02,.02,.98,.93))
k('ankara',B+'094_devlet_mahallesi.jpg',(.02,.03,.98,.97))
k('asker',B+'192_film_k55.jpg',(.03,.03,.97,.97))
k('ikili',Y+'hemer_ikili.jpg',(.03,.02,.98,.95))
k('basbakan',B+'137_saracoglu.jpg',(.02,.02,.98,.98))
k('vagon',Y+'fredriksskans.jpg',(.60,.12,.99,.92))
k('meclis',B+'164_meclis_bina.jpg',(.02,.02,.98,.97))
k('tutanak',Y+'tutanak_s206.jpg')
k('sinir42',Y+'sinir_1942.jpg',(.01,.01,.965,.99))
k('gar97',Y+'akyaka_1997.jpg',(.01,.02,.985,.975),True)
k('molotov',Y+'molotov.jpg',(.02,.02,.98,.96))
k('yuk',Y+'fredriksskans.jpg',(.01,.10,.37,.90))
k('yalta',Y+'yalta_masa.jpg',(.02,.02,.98,.97))
k('adamlar',Y+'hamburg_vagon.jpg',(.12,.0,.70,.42))
k('gar',Y+'akyaka_gar.jpg',(.01,.02,.99,.97),True)
