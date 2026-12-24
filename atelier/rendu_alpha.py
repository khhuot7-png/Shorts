import sys,base64,subprocess,io
from playwright.sync_api import sync_playwright
n,N,out=sys.argv[1],int(sys.argv[2]),sys.argv[3]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':1080,'height':1920});g.on('pageerror',lambda e:print('ERR',e));g.goto(f'file:///home/claude/studio/{n}.html');g.evaluate('async()=>{await window.ready}');g.evaluate('t=>{frame(t)}',1)
    if len(sys.argv)>4:
        from PIL import Image
        ts=[float(v) for v in sys.argv[4:]];S=Image.new('RGB',(6*330,-(-len(ts)//6)*586),(70,90,110))
        for i,t in enumerate(ts):
            im=Image.open(io.BytesIO(base64.b64decode(g.evaluate('t=>frame(t)',t)))).resize((324,576));S.paste(im,((i%6)*330,(i//6)*586),im)
        S.save(n+'_sheet.jpg',quality=88)
    else:
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','png','-i','-','-c:v','qtrle','-pix_fmt','argb',out],stdin=subprocess.PIPE)
        for i in range(N):ff.stdin.write(base64.b64decode(g.evaluate('t=>frame(t)',i/30)))
        ff.stdin.close();print(ff.wait())
    b.close()
