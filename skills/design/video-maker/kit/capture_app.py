# Captures the real live screens at 3x for the ad.
import sys,json
from playwright.sync_api import sync_playwright
S=sys.argv[1]; U='https://lux-liwa.pages.dev'; O=S+'/ad/public/'; IN=S+'/shots/in/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream',f'--use-file-for-fake-audio-capture={S}/q.wav'])
    box={}
    def go(tag,w,h,phone,scale,photo,price,guess):
        c=b.new_context(viewport={'width':w,'height':h},has_touch=phone,is_mobile=phone,device_scale_factor=scale,permissions=['microphone']); g=c.new_page(); g.goto(U); g.wait_for_timeout(500)
        def shot(n,sel=None):
            g.wait_for_timeout(350); g.screenshot(path=f'{O}{tag}-{n}.png')
            if sel: r=g.locator(sel).first.bounding_box(); box[f'{tag}-{n}']=[round(r['x']+r['width']/2),round(r['y']+r['height']/2)]
        shot('photo','[data-screen=photo] .primary, [data-screen=photo] label')
        g.set_input_files('#camera',IN+photo); g.wait_for_function("document.querySelector('#name').value!==''",timeout=25000)
        g.fill('#price',str(price)); g.evaluate("document.activeElement.blur()"); shot('check','#make')
        g.wait_for_timeout(2500); g.click('#make'); g.wait_for_selector('[data-screen=way]:not([hidden])',timeout=30000); shot('way',f'#ways button:nth-child({guess})')
        g.locator(f'#ways button:nth-child({guess})').click(); shot('why','#way-next')
        g.click('#way-next'); shot('words','#words .hear'); box[tag+'-list']=g.eval_on_selector_all('#words li','e=>e.map(x=>[x.querySelector(".en").textContent,x.querySelector(".ar").textContent])'); g.click('[data-screen=words] [data-next]'); shot('pitch','[data-screen=pitch] [data-next]'); g.click('[data-screen=pitch] [data-next]')
        for i in range(3):
            g.fill('#reply','It is %d dirhams each.'%price if i<2 else 'Yes yes, very safe, no problem!'); 
            if i==2: g.evaluate("document.activeElement.blur()"); shot('ask','#send'); box[tag+'-question']=g.inner_text('#chat')
            g.click('#send'); g.wait_for_selector('.note',timeout=30000)
            if i==2: shot('coach'); box[tag+'-coach']=g.inner_text('.note')
            g.click('#next-question')
        while g.locator('[data-screen=change]').is_visible():
            for i in range(3):
                g.locator('#choices button').nth(i).click()
                if g.locator('#next-sum').is_visible(): break
            g.click('#next-sum')
        g.click('#go-live'); shot('live','#mic-tourist'); g.click('#mic-tourist'); g.wait_for_timeout(500); shot('listen','#mic-tourist'); g.wait_for_timeout(3400); g.click('#mic-tourist'); g.wait_for_selector('#heard .play',timeout=30000); shot('reply','#heard .play'); box[tag+'-text']=g.inner_text('#heard')
        if phone: g.click('#tab-change')
        g.click('#moreItems'); shot('till','#notes button:nth-child(5)'); g.locator('#notes button').nth(4).click(); shot('change'); c.close()
    go('p',390,844,True,3,'ad-pineapple.jpg',15,1)
    go('d',1440,900,False,1.5,'ad-honey.jpg',60,3)
    for photo,tag in (('ad-shoe.jpg','shoe'),('ad-honey.jpg','honey')):
        c=b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True,device_scale_factor=3); g=c.new_page(); g.goto(U)
        g.set_input_files('#camera',IN+photo); g.wait_for_function("document.querySelector('#name').value!==''",timeout=25000); g.fill('#price','60'); g.click('#make'); g.wait_for_selector('[data-screen=way]:not([hidden])',timeout=30000)
        g.wait_for_timeout(300); g.screenshot(path=f'{O}{tag}-way.png'); r=g.locator(f'#ways button:nth-child({2 if tag=="shoe" else 3})').bounding_box(); box[tag+'-way']=[round(r['x']+r['width']/2),round(r['y']+r['height']/2)]
        g.locator(f'#ways button:nth-child({2 if tag=="shoe" else 3})').click(); g.wait_for_timeout(400); g.screenshot(path=f'{O}{tag}-why.png'); c.close()
    json.dump(box,open(O+'box.json','w'),ensure_ascii=False,indent=1); print(json.dumps(box,ensure_ascii=False)); b.close()
