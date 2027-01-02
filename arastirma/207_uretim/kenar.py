# her sahnede, kameranın 3 yakınlığında kenar bandı ölçümü (kontrol.py kenar_bant)
import sys,cv2;sys.path[:0]=['.','arastirma/207_uretim']
import kontrol;from liste import S;from kut import kut
for n,s in enumerate(S,1):
    f='/tmp/207p/%s.jpg'%s[2];im=cv2.imread(f);x,y,w,h=kut(s,f)
    for z in(0,.0536,.1):
        c=cv2.resize(im[int(y+h*z):int(y+h-h*z),int(x+w*z):int(x+w-w*z)],(270,480),interpolation=cv2.INTER_AREA);v,m=kontrol.kenar_bant(cv2,c)
        if v or (n==10):print(n,z,v,{k:round(a,1) for k,a in m.items()})
