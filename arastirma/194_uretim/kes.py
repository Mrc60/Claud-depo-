from PIL import Image
B='assets/belgeler/'
def k(ad,f,c=(0,0,1,1)):
    a=Image.open(f).convert('RGB');w,h=a.size;a=a.crop((int(c[0]*w),int(c[1]*h),int(c[2]*w),int(c[3]*h)))
    if ad in('harita','meclis'):a=a.convert('L').convert('RGB')
    if a.height<1200:s=1200/a.height;a=a.resize((int(a.width*s),1200),Image.LANCZOS)
    a.save(B+'194_s_'+ad+'.jpg',quality=94)
P='assets/yedek/194_'
k('bas',P+'blower_bas1946.jpg',(0,.13,1,.93));k('bluebird',P+'kurtaran_bluebird.jpg');k('b1944',P+'blower_1944.jpg');k('b1944',P+'blower_1944.jpg',(.30,0,.68,1));k('b1944_b',P+'blower_1944.jpg',(.67,.02,1,.92))
k('harita',B+'098_bogaz1915.jpg');k('nabo_a',P+'naboland.jpg',(0,.02,1,.9));k('nabo_a',P+'naboland.jpg',(.58,.02,.95,.9));k('nabo_b',P+'naboland.jpg',(.26,.02,.585,.9))
k('yan',P+'blower_yan1946.jpg',(0,.22,1,.92));k('yatakhane',P+'denizalti_yatakhane1943.jpg',(.04,.03,.96,.96));k('teknisyen',P+'denizalti_teknisyen1943.jpg',(.03,.04,.97,.96));k('motor',P+'denizalti_motor1943.jpg',(.03,.03,.97,.96))
k('iskele',P+'blower_iskele1944.jpg',(.05,.10,.97,.97));k('bluebird',P+'kurtaran_bluebird.jpg',(.41,0,.86,1));k('bluebird_b',P+'kurtaran_bluebird.jpg',(0,.05,.42,1));k('can_guverte',P+'can_guverte1939.jpg',(.02,.05,.98,.93))
k('can_deniz',P+'can_deniz1939.jpg',(0,.05,1,.99));k('squalus',P+'can_squalus.jpg');k('bogaz',B+'098_chanak_bogaz.jpg',(.08,.18,.93,.86));k('sancak',P+'blower_sancak.jpg')
k('meclis',B+'164_meclis_bina.jpg');k('kanun','/tmp/k194/k-1.jpg',(.03,.02,.97,.98));k('havuz',P+'blower_havuz.jpg',(0,.03,1,1));k('cizim',P+'can_cizim.jpg',(0,.05,1,1));k('sperry',P+'sperry_1950.jpg')
