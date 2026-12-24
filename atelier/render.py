import sys,base64,subprocess,os
from playwright.sync_api import sync_playwright
FPS=30;name=sys.argv[1];mode=sys.argv[2]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':1080,'height':1920});pg.on('pageerror',lambda e:print('ERR',e));pg.on('console',lambda m:print('LOG',m.text))
    pg.goto('file://'+os.path.abspath(name+'.html'));pg.evaluate('async()=>{await window.ready}')
    pg.evaluate('t=>{frame(t)}',1)
    if mode=='test':
        from PIL import Image;import io
        ts=[float(s) for s in sys.argv[3:]];cols=6;rows=-(-len(ts)//cols);cw=400;ch=711
        s=Image.new('RGB',(cols*(cw+6),rows*(ch+6)))
        for i,t in enumerate(ts):
            im=Image.open(io.BytesIO(base64.b64decode(pg.evaluate('t=>frame(t)',t))));s.paste(im.resize((cw,ch),Image.LANCZOS),((i%cols)*(cw+6),(i//cols)*(ch+6)))
        s.save(f'{name}_sheet.jpg',quality=88)
    else:
        a,z,out=int(sys.argv[3]),int(sys.argv[4]),sys.argv[5];tmp=out.replace('.mp4','.tmp.mp4')
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','19','-g','60','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',tmp],stdin=subprocess.PIPE)
        for i in range(a,z): ff.stdin.write(base64.b64decode(pg.evaluate('t=>frame(t)',i/FPS)))
        ff.stdin.close()
        if ff.wait()==0: os.rename(tmp,out)
    b.close()
