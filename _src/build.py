#!/usr/bin/env python3
"""Builds every page of the site. Edit the text here, then run: python3 _src/build.py

To show a contact email on the site, set the MMPT_EMAIL environment variable before running.
"""
import html, json, os, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
URL = 'https://www.mooremovementpersonaltraining.com'
IMG = json.loads((ROOT / '_src/images.json').read_text())
UPDATED = '2026-12-30'
PHONE, TEL = '0434 084 812', '+61434084812'
EMAIL = os.environ.get('MMPT_EMAIL', '')
MAIL = f'<br><a href="mailto:{EMAIL}">{EMAIL}</a>' if EMAIL else ''
GOOGLE = 'https://www.google.com/maps/search/?api=1&amp;query=Moore+Movement+Personal+Training+Ballarat'
MAP = 'https://www.google.com/maps/search/?api=1&amp;query=898+Humffray+St+South+Mount+Pleasant+VIC+3350'
SOCIAL = [('Instagram', 'https://www.instagram.com/noahmoorept/'),
          ('Facebook', 'https://www.facebook.com/profile.php?id=61568670375197'),
          ('TikTok', 'https://www.tiktok.com/@mmpt.nm')]
RATING = '5.0 from 49 Google reviews'

# name, anchor, text on the areas page. Add a suburb here and it appears across the site.
# The first 8 are also listed in the footer.
SUBURBS = [
    ('Ballarat Central', 'ballarat-central', 'Close to work or home, whichever suits. Meet Noah at IronOak Gym just south of the centre, or book a mobile session at your place around your work day.'),
    ('Mount Pleasant', 'mount-pleasant', 'This is home base. IronOak Gym is at 898 Humffray St South, so Mount Pleasant locals get a full gym setup on their doorstep. Mobile sessions are available too.'),
    ('Sebastopol', 'sebastopol', 'On the south-west side of Ballarat and handy to Mount Pleasant. Train at IronOak Gym, or have Noah bring the equipment to your garage, lounge room or backyard.'),
    ('Alfredton', 'alfredton', 'Out west with a full calendar? Mobile PT saves you the drive across town. It works well for couples and parents who would rather train at home, 1:1 or 2:1.'),
    ('Wendouree', 'wendouree', 'Noah brings weights and coaching to Wendouree homes and nearby outdoor spaces. A good option if a busy gym floor has been the thing putting you off.'),
    ('Delacombe', 'delacombe', 'If you have a garage or a bit of backyard, you have enough room to train. Noah brings the gear to Delacombe for 45 or 60 minute sessions.'),
    ('Buninyong', 'buninyong', 'Skip the trip into town. Mobile sessions come to you in Buninyong, or head up to IronOak Gym in Mount Pleasant when you want racks, machines and turf.'),
    ('Mount Clear', 'mount-clear', 'You are close to IronOak Gym in Mount Pleasant, so gym and home sessions are both easy. You can also do a mix of the two.'),
    ('Lucas', 'lucas', 'Lucas is mostly newer homes, and a double garage makes a great training space. Noah brings the bench, weights and plan to you.'),
    ('Lake Wendouree', 'lake-wendouree', 'Train at home, or make the most of the outdoors with a session in a nearby open space. Suits people who like fresh air more than a gym floor.'),
    ('Ballarat North', 'ballarat-north', 'Mobile sessions save you crossing town before or after work. Go 1:1, or split the session with your partner or a friend.'),
    ('Miners Rest', 'miners-rest', 'No need to drive into Ballarat to see a trainer. Noah comes out to Miners Rest with everything you need for a full session.'),
    ('Ballarat East', 'ballarat-east', 'Pick what suits your week: a home session in Ballarat East, or the full gym at IronOak in neighbouring Mount Pleasant.'),
    ('Golden Point', 'golden-point', 'You are right next to Mount Pleasant, so IronOak Gym is an easy choice. Want privacy while you build confidence? Start at home instead.'),
    ('Redan', 'redan', 'Close to both the centre of town and IronOak Gym. Good for regular gym coaching, with a home session as a backup in busy weeks.'),
    ('Newington', 'newington', 'Home sessions in Newington run for 45 or 60 minutes. A lounge room or small backyard is usually plenty of space to start.'),
    ('Canadian', 'canadian', 'A short trip to IronOak Gym if you want racks and machines, or have Noah set up at your place and skip the trip.'),
    ('Mount Helen', 'mount-helen', 'Studying, working or raising a family in Mount Helen? Train at home around your timetable, or meet Noah at IronOak Gym.'),
    ('Brown Hill', 'brown-hill', 'On the north-east side of town, mobile PT means no cross-town drive. Your program, equipment and coaching all arrive together.'),
    ('Black Hill', 'black-hill', 'New to exercise or getting back into it? Start in your own space in Black Hill, at your own level, with Noah teaching each movement.'),
    ('Winter Valley', 'winter-valley', 'Set up in the garage, the backyard or a spare room. Noah brings the gear to Winter Valley and builds the program around your goals.'),
    ('Creswick', 'creswick', 'Outside Ballarat but still covered. Noah travels to Creswick for mobile sessions, so you get in-person coaching without the drive.'),
]

AZ = sorted(SUBURBS)

def pic(name, alt, sizes='(max-width:640px) 100vw, 50vw', cls='photo', eager=False):
    m = IMG[name]; ws = m['ws']; w = ws[min(1, len(ws) - 1)]
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<img class="{cls}" src="/img/{name}-{w}.webp" srcset="' + ', '.join(f'/img/{name}-{x}.webp {x}w' for x in ws)
            + f'" sizes="{sizes}" width="{w}" height="{round(m["h"] * w / m["w"])}" alt="{html.escape(alt)}" {load}>')

STARS = '<span class="stars" role="img" aria-label="5 out of 5 stars">★★★★★</span>'
RATE = f'<p class="rating">{STARS} {RATING}</p>'
BOOK = '<a class="btn" href="/contact">Book your free session</a>'
CALL = f'<a class="btn alt" href="tel:{TEL}">Call {PHONE}</a>'
def ticks(*x): return '<ul class="ticks">' + ''.join(f'<li>{i}</li>' for i in x) + '</ul>'
def steps(*x): return '<ol class="steps">' + ''.join(f'<li>{i}</li>' for i in x) + '</ol>'
def suburbs(): return '<ul class="suburbs">' + ''.join(f'<li><a href="/areas#{a}">{n}</a></li>' for n, a, _ in AZ) + '</ul>'
def quote(text, who): return f'<div class="card"><p>{STARS}</p><blockquote><p>{text}</p></blockquote><p class="who">{who}</p></div>'
def faq(items, title='Common questions'):
    return (f'<section><div class="wrap narrow"><h2>{title}</h2>' + ''.join(f'<details class="q"><summary>{q}</summary><p>{a}</p></details>' for q, a in items) + '</div></section>')
def hero(h1, body, img, alt, extra=''):
    return f'''<div class="hero"><div class="wrap split"><div>{extra}<h1>{h1}</h1>{body}<div class="btns">{BOOK}{CALL}</div>{RATE}</div>{pic(img, alt, '(max-width:980px) 92vw, 500px', eager=True)}</div></div>'''
def crumb(name): return f'<p class="crumbs"><a href="/">Home</a> / {name}</p>'
def cta(h='Your first session is free', p='Tell Noah what you want to work on. He will call or message you to line up a time.'):
    return f'<section class="cta"><div class="wrap narrow"><h2>{h}</h2><p>{p}</p><div class="btns">{BOOK}{CALL}</div></div></section>'

R = {
'lucas': ('Noah is an excellent PT, very constructive and knowledgeable and incredibly helpful when training in the gym.', 'Lucas Boland'),
'ashton': ('Having had a number of coaches over the years, I had a sound grasp of what I needed to do in the gym but had a need for motivation, confidence and for a coach that understands the real life barriers to reaching my full potential and goals. I engaged Noah as a coach two months ago now and Noah has supported my return to the gym with an open mind, a unique ability to tailor sessions to my individual needs and a supportive approach to my goals. He is receptive to feedback and constantly seeks input to ensure sessions are on par with my goals. […]', 'Ashton K'),
'kate': ('Noah has a fantastic ability to motivate and challenge our family during our fitness journey. He works with our son to improve his strength and confidence all while having fun. I sit in an office all day, and Noah has me doing cardio and weights. […] His approach has us coming back several times a week as he makes it enjoyable and fun. Thanks Noah we appreciate you!', 'Kate A'),
'heidy': ("I've been training with Noah for a while now and honestly couldn't recommend him more. He's friendly, easy to get along with, and knows exactly how to push you without making it feel overwhelming. Every session is different, well planned, and keeps me motivated. A great coach and would highly recommend", 'Heidy H'),
'isabella': ("Noah is an awesome PT. He's really supportive, easy to get along with, and knows how to push you in a way that actually motivates you. If you're in Ballarat looking for a great personal trainer, I'd definitely recommend Noah.", 'Isabella M'),
'jo': ("I've been working with Noah since November 2024. He has worked closely with me, targeting large muscle groups and consistently increasing my weights as I gain strength. Always friendly and accommodating, but not afraid to get the best out of me.", 'Jo'),
'tess': ("Noah is such a friendly and supportive trainer. He always goes above and beyond to cater for his clients, making sure sessions are tailored to individual needs. Highly recommend if you're looking for a PT who genuinely cares about your goals!", 'Tess'),
'jasmine': ('Incredibly kind, understanding and respectful. Noah is the type of person that genuinely wants to see you push yourself to be the best version of you. He is there to see you succeed in your journey and enjoy it along the way.', 'Jasmine'),
'simon': ('Noah has a genuine passion for getting results for his clients and working with them to achieve their goals. He has excellent knowledge of contemporary training methods and how to apply these.', 'Simon'),
}
CARD = '(max-width:640px) 92vw, (max-width:980px) 46vw, 370px'
HALF = '(max-width:980px) 92vw, 500px'
WIDE = '(max-width:640px) 92vw, 550px'
SMALL = '(max-width:640px) 46vw, 370px'

P = {}
P['index'] = dict(path='/', nav='Home', title='Personal Trainer Ballarat | Moore Movement PT',
 desc='Personal trainer in Ballarat. Train 1:1 or 2:1 with Noah at IronOak Gym, Mt Pleasant, or have mobile PT come to your home. First session free.', body=
 hero('Personal trainer in <span>Ballarat</span>', '<p>Get stronger, lose weight and feel confident training. Work with Noah at IronOak Gym in Mount Pleasant, or have the whole session brought to your home.</p>', 'noah-coaching-client-ironoak-gym', 'Noah Moore coaching a personal training client at IronOak Gym in Ballarat')
 + f'''<section><div class="wrap"><h2>Two ways to train with Noah</h2><p>Same coaching and same structure. You pick the place.</p><div class="grid two">
<div class="card">{pic('ironoak-gym-weights-area', 'Weights area at IronOak Gym in Mount Pleasant, Ballarat', WIDE)}<h3>Personal training at IronOak Gym</h3><p>Face-to-face coaching with a full gym setup in Mount Pleasant.</p>{ticks('You enjoy a gym environment', 'You want racks, machines and turf', 'You have strength, fitness or body composition goals')}<p class="go"><a href="/ironoak">See IronOak Gym PT</a></p></div>
<div class="card">{pic('mobile-personal-trainer-ballarat', 'Noah, mobile personal trainer in Ballarat, with training equipment in his car', WIDE)}<h3>Mobile personal training</h3><p>Fully equipped sessions at your home or outdoors, across Ballarat.</p>{ticks('You want to skip the travel', 'You prefer the privacy of home', 'A busy gym makes you uncomfortable')}<p class="go"><a href="/mobile-pt">See mobile PT</a></p></div></div></div></section>'''
 + '''<section class="tint"><div class="wrap"><h2>How Noah can help you</h2><div class="grid">
<div class="card"><h3>Build strength</h3><p>Learn to lift with good technique, then add weight at a pace that suits you.</p></div>
<div class="card"><h3>Lose weight</h3><p>Structured training and regular accountability, so you keep turning up.</p></div>
<div class="card"><h3>Gain confidence</h3><p>Never set foot in a gym? Noah has worked through his own confidence struggles, and starts at your level.</p></div>
<div class="card"><h3>Get back into it</h3><p>Ease back into training after time off, with sessions built around where you are now.</p></div>
<div class="card"><h3>Fit training into a busy week</h3><p>45 or 60 minute mobile sessions, with no travel and nothing to set up.</p></div>
<div class="card"><h3>Train together</h3><p>Bring your partner, a friend or a family member for a 2:1 session.</p></div></div></div></section>'''
 + f'''<section><div class="wrap split">{pic('lucas-transformation-1', 'Before and after: Lucas went from 85kg to 73kg training with Moore Movement PT in Ballarat', HALF)}<div><h2>Lucas: 85kg to 73kg</h2><blockquote><p>“{R['lucas'][0]}”</p></blockquote><p class="who">{R['lucas'][1]}</p><div class="btns"><a class="btn alt" href="/reviews">Read more reviews</a></div></div></div></section>'''
 + f'''<section class="tint"><div class="wrap"><h2>What Ballarat clients say</h2><div class="grid">{quote(*R['heidy'])}{quote(*R['isabella'])}{quote(*R['jo'])}</div></div></section>'''
 + f'''<section><div class="wrap split flip"><div><h2>How to get started</h2>{steps('<strong>Send an enquiry</strong> or call Noah.', '<strong>Have a free consultation</strong> to talk through your goals and training history.', '<strong>Do your first session free</strong>, at IronOak Gym or at your place.', '<strong>Start your program</strong>, built around you.')}<div class="btns">{BOOK}</div></div>{pic('bench-press-coaching-ballarat', 'Noah spotting a client on the bench press at IronOak Gym Ballarat', HALF)}</div></section>'''
 + f'''<section class="tint"><div class="wrap"><h2>Suburbs Noah works in</h2><p>Based in Mount Pleasant, with mobile sessions across Ballarat and surrounds.</p>{suburbs()}<p><a href="/areas">See all service areas</a></p></div></section>'''
 + faq([('Is the first session really free?', 'Yes. The consultation and your first session are both free.'),
        ('Do you work with beginners?', 'Yes. Sessions start at your level, and Noah teaches each exercise step by step.'),
        ('Where are you based?', 'IronOak Gym, 898 Humffray St South, Mount Pleasant. Noah also travels to homes across Ballarat for mobile sessions.')]) + cta())

P['our-services'] = dict(path='/our-services', nav='Services', title='Personal Training Services Ballarat | Moore Movement',
 desc='1:1 and 2:1 personal training in Ballarat, mobile PT at your home, and individualised training programs with Noah Moore. First session free.', body=
 hero('Personal training services in Ballarat', '<p>Coaching built around your goals, your experience and your week. Train at IronOak Gym, or have the session come to you.</p>', 'bench-press-coaching-ballarat', 'Noah coaching a dumbbell bench press at IronOak Gym in Ballarat', crumb('Services'))
 + f'''<section><div class="wrap"><h2>What Noah offers</h2><div class="grid">
<div class="card">{pic('deadlift-training-ballarat', 'Barbell deadlift training at IronOak Gym Ballarat', CARD)}<h3>1:1 and 2:1 at IronOak Gym</h3><p>60 minute sessions in Mount Pleasant with full gym equipment. Focused on strength, endurance and overall fitness.</p><p class="go"><a href="/ironoak">IronOak Gym PT</a></p></div>
<div class="card">{pic('mobile-personal-trainer-ballarat', 'Mobile personal trainer Noah with equipment ready for a home session in Ballarat', CARD)}<h3>Mobile personal training</h3><p>45 or 60 minute sessions at your home or outdoors, throughout Ballarat and surrounds. All equipment supplied.</p><p class="go"><a href="/mobile-pt">Mobile PT</a></p></div>
<div class="card">{pic('ironoak-gym-dumbbells', 'Dumbbell rack at IronOak Gym Ballarat', CARD)}<h3>Individualised training program</h3><p>A program written for you, focused on strength, endurance and overall wellness, and matched to your goals.</p><p class="go"><a href="/contact">Ask about a program</a></p></div></div></div></section>'''
 + f'''<section class="tint"><div class="wrap split top"><div><h2>What you get</h2>{ticks('Free consultation and first session', 'A program built for you', 'Technique coaching', 'Training app access', 'Weekly check-ins')}</div><div><h2>What Noah can help with</h2>{ticks('Building strength and muscle', 'Weight loss and body composition', 'General fitness and endurance', 'Confidence in and out of the gym', 'Learning to lift properly', 'Getting back into training')}</div></div></section>'''
 + '<section><div class="wrap"><h2>Gym or mobile: which suits you?</h2><div class="grid two"><div class="card"><h3>Choose IronOak Gym if you</h3>'
 + ticks('Enjoy training in a gym environment', 'Want access to a full gym setup', 'Prefer coaching in a professional facility') + '<p class="go"><a href="/ironoak">More about IronOak PT</a></p></div><div class="card"><h3>Choose mobile PT if you</h3>'
 + ticks('Want to save time travelling', 'Prefer training privately at home', 'Feel self-conscious in a gym') + '<p class="go"><a href="/mobile-pt">More about mobile PT</a></p></div></div></div></section>'
 + cta('Not sure which one fits?', 'Book the free consultation and Noah will help you choose. You can do a mix of both.'))

P['mobile-pt'] = dict(path='/mobile-pt', nav='Mobile PT', title='Mobile Personal Trainer Ballarat | Moore Movement',
 desc='Mobile personal trainer in Ballarat. 1:1 and 2:1 sessions at your home or outdoors, all equipment supplied. 45 or 60 minutes. First session free.', body=
 hero('Mobile personal trainer in <span>Ballarat</span>', '<p>No gym and no travel. Noah brings the equipment, coaching and program to your home or a nearby outdoor space.</p>', 'mobile-personal-trainer-ballarat', 'Noah Moore, mobile personal trainer, with kettlebells and a bench at his car in Ballarat', crumb('Mobile PT'))
 + f'''<section><div class="wrap split top"><div><h2>Good for you if</h2>{ticks("You're short on time", "You'd rather train privately", "A busy gym floor puts you off", "You want training to fit around home life", "You want to train with a partner (2:1)")}</div><div><h2>What's included</h2>{ticks('1:1 or 2:1 coaching', '45 or 60 minute sessions', 'All training equipment brought to you', 'A program built around your goals', 'Weekly check-ins and training app access')}</div></div></section>'''
 + f'''<section class="tint"><div class="wrap narrow"><h2>How it works</h2>{steps('<strong>Send an enquiry.</strong> Tell Noah your suburb and what you want to work on.', '<strong>Have a free consultation.</strong> You talk through your goals and check your space.', '<strong>Do your free first session.</strong> Noah brings everything.', '<strong>Start your program</strong>, with weekly check-ins.')}<div class="btns">{BOOK}</div></div></section>'''
 + f'''<section><div class="wrap"><h2>Where mobile sessions run</h2><p>Mobile PT is offered throughout Ballarat and surrounds, including:</p>{suburbs()}<p>Not on the list? <a href="/contact">Ask Noah</a> if he can get to you.</p></div></section>'''
 + f'''<section class="tint"><div class="wrap"><h2>What clients say</h2><div class="grid two">{quote(*R['kate'])}{quote(*R['tess'])}</div></div></section>'''
 + faq([('What space do I need?', 'A lounge room, garage, backyard or local park can work. Noah checks yours at the consultation.'),
        ('Do I need any equipment?', 'No. It comes with Noah.'),
        ("I'm a beginner. Is that OK?", 'Yes. Sessions start at your level.'),
        ('Can two of us train together?', 'Yes. 2:1 sessions suit couples, friends and family members.'),
        ('Can I mix mobile and gym sessions?', 'Yes. You can train at home some weeks and at <a href="/ironoak">IronOak Gym</a> on others.')], 'Mobile PT questions') + cta('Try a mobile session for free'))

P['ironoak'] = dict(path='/ironoak', nav='IronOak Gym', title='IronOak Gym Personal Trainer, Ballarat | Moore Movement',
 desc='Personal training at IronOak Gym, 898 Humffray St South, Mt Pleasant, Ballarat. 60 minute 1:1 or 2:1 coaching with Noah Moore. First session free.', body=
 hero('Personal training at <span>IronOak Gym</span>, Ballarat', '<p>Face-to-face coaching in Mount Pleasant for people who want to get stronger, fitter and more confident in the gym.</p>', 'noah-moore-personal-trainer-ballarat', 'Personal trainer Noah Moore talking with a client at IronOak Gym Ballarat', crumb('IronOak Gym'))
 + f'''<section><div class="wrap split top"><div><h2>Your sessions</h2>{ticks('60 minutes, 1:1 or 2:1', 'Technique taught step by step', 'A program matched to your goals', 'Training app access and weekly check-ins')}</div><div><h2>Your first visit</h2><p>You talk through your goals and training history, then Noah runs your first session. Both are free.</p><p>Wear comfortable training gear and bring a water bottle.</p></div></div></section>'''
 + f'''<section class="tint"><div class="wrap"><h2>Inside IronOak Gym</h2><p>IronOak (also listed as Iron Oak 24/7 Gym) has room to lift, push and move, with free weights, machines, racks and a large turf area.</p><div class="pair">{pic('ironoak-gym-turf-area', 'Turf training area at IronOak Gym Ballarat', '(max-width:640px) 92vw, 370px', '')}{pic('ironoak-gym-weights-area', 'Racks, machines and rings at IronOak Gym Ballarat', SMALL, '')}{pic('ironoak-gym-dumbbells', 'Dumbbells at IronOak Gym Ballarat', SMALL, '')}{pic('ironoak-gym-ballarat-floor', 'Wide view of the gym floor at IronOak Gym in Mount Pleasant', SMALL, '')}{pic('sled-push-training', 'Client pushing a sled on the turf at IronOak Gym', SMALL, '')}{pic('ski-erg-training', 'Client using the ski erg at IronOak Gym', '(max-width:640px) 92vw, 370px', '')}</div></div></section>'''
 + f'''<section><div class="wrap split"><div><h2>Where to find us</h2><p><strong>IronOak Gym</strong><br>898 Humffray St South<br>Mount Pleasant VIC 3350</p><p>Close to town, and handy to Sebastopol, Mount Clear and Ballarat Central.</p><div class="btns"><a class="btn alt" href="{MAP}" rel="noopener">Get directions</a></div></div>{quote(*R['lucas'])}</div></section>'''
 + faq([('Is Moore Movement the same business as IronOak Gym?', 'No. Moore Movement Personal Training is Noah’s business. He coaches his clients at IronOak Gym.'),
        ('I have never been in a gym. Can I start here?', 'Yes. Noah shows you how everything works and starts you at your level.'),
        ('What if I would rather train at home?', 'Have a look at <a href="/mobile-pt">mobile personal training</a>. Noah brings the equipment to you.')], 'IronOak Gym PT questions') + cta('Try a session at IronOak for free'))

P['areas'] = dict(path='/areas', nav='Areas', title='Personal Trainer Service Areas in Ballarat | Moore Movement',
 desc=f'Personal training in {len(SUBURBS)} Ballarat areas, including Alfredton, Buninyong, Delacombe, Lucas, Sebastopol and Wendouree. Gym or mobile PT.', body=
 hero('Personal training across Ballarat', '<p>Train at IronOak Gym in Mount Pleasant, or book mobile PT in your suburb. Here is where Noah works.</p>', 'ironoak-gym-turf-area', 'Turf area at IronOak Gym in Mount Pleasant, Ballarat', crumb('Areas'))
 + '<section class="tint"><div class="wrap"><h2>Suburbs Noah covers</h2><div class="grid two">' + ''.join(f'<div class="card" id="{a}"><h3>Personal trainer in {n}</h3><p>{t}</p></div>' for n, a, t in AZ)
 + '''</div></div></section><section><div class="wrap narrow"><h2>Don't see your suburb?</h2><p>Noah covers Ballarat and surrounds, so it is worth asking. Send your suburb through and he will tell you if he can get there.</p><p>Compare <a href="/mobile-pt">mobile personal training</a> with <a href="/ironoak">training at IronOak Gym</a>.</p></div></section>''' + cta())

P['about-us'] = dict(path='/about-us', nav='About', title='About Noah, Ballarat Personal Trainer | Moore Movement',
 desc='Meet Noah Moore, a Ballarat personal trainer helping clients build strength and confidence at IronOak Gym and through mobile PT.', body=
 hero('Meet Noah, your Ballarat personal trainer', '<p>Noah Moore has worked in the fitness industry for over 3 years. His passion is helping clients gain confidence, in and out of the gym.</p>', 'noah-moore-personal-trainer-ballarat', 'Noah Moore, personal trainer and owner of Moore Movement in Ballarat', crumb('About'))
 + f'''<section><div class="wrap split flip"><div><h2>Why Noah coaches</h2><p>Noah has had his own challenges with self-confidence. That is why he loves working with people who have been in the same boat, and helping them grow and back themselves.</p><p>If walking into a gym feels like a big step, he gets it. You start at your level and build from there.</p></div>{pic('deadlift-training-ballarat', 'Barbell training session at IronOak Gym in Ballarat', HALF)}</div></section>'''
 + '''<section class="tint"><div class="wrap"><h2>What to expect</h2><div class="grid"><div class="card"><h3>Sessions made for you</h3><p>Your goals, experience and lifestyle shape the plan.</p></div><div class="card"><h3>Clear coaching</h3><p>You learn how to do each exercise properly, step by step.</p></div><div class="card"><h3>A push that feels right</h3><p>Clients say Noah knows how to push you without making it overwhelming.</p></div></div></div></section>'''
 + f'''<section><div class="wrap"><h2>What clients say about Noah</h2><div class="grid two">{quote(*R['jasmine'])}{quote(*R['simon'])}</div></div></section>''' + cta('Come and meet Noah'))

P['reviews'] = dict(path='/reviews', nav='Reviews', title='Personal Training Reviews Ballarat | Moore Movement',
 desc='Rated 5.0 from 49 Google reviews. Read client reviews and see results from Moore Movement Personal Training in Ballarat.', body=
 f'''<div class="hero"><div class="wrap narrow">{crumb('Reviews')}<h1>What Ballarat clients say</h1><p>Rated {RATING}. Here is what clients say about training with Noah.</p><div class="btns">{BOOK}<a class="btn alt" href="{GOOGLE}" rel="noopener">Find us on Google</a></div></div></div>
<section><div class="wrap"><h2>Lucas: 85kg to 73kg</h2><blockquote><p>“{R['lucas'][0]}”</p></blockquote><p class="who">{R['lucas'][1]}</p><div class="gallery" tabindex="0" role="region" aria-label="Lucas before and after photos, scroll sideways">'''
 + ''.join(pic(f'lucas-transformation-{i}', f'Lucas before at 85kg and after at 73kg, {v}', '(max-width:640px) 80vw, 520px', '', i == 1) for i, v in enumerate(['front view', 'front flexed view', 'side view', 'back view', 'back flexed view'], 1))
 + '</div></div></section><section class="tint"><div class="wrap"><h2>Client reviews</h2><div class="grid two">' + ''.join(quote(*R[k]) for k in 'ashton kate heidy isabella jo tess jasmine simon'.split()) + '</div></div></section>' + cta('Ready to start?'))

P['contact'] = dict(path='/contact', nav='Contact', title='Contact a Ballarat Personal Trainer | Moore Movement',
 desc='Call 0434 084 812 or send an enquiry to book your free personal training session in Ballarat, at IronOak Gym or your home.', body=f'''<div class="hero"><div class="wrap split"><div>{crumb('Contact')}<h1>Book your free session</h1><p>Send your details and Noah will get back to you personally. Prefer to talk? Give him a call.</p>
<p><strong>Phone:</strong> <a href="tel:{TEL}">{PHONE}</a>{MAIL}<br><strong>Gym:</strong> <a href="{MAP}" rel="noopener">898 Humffray St South, Mount Pleasant VIC 3350</a><br><strong>Mobile PT:</strong> <a href="/areas">Ballarat and surrounds</a></p>{RATE}</div>
<form name="contact" method="POST" action="/thank-you" data-netlify="true" data-netlify-honeypot="bot-field"><input type="hidden" name="form-name" value="contact"><p class="hp"><label>Leave this blank <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
<div class="row"><div class="field"><label for="first">First name</label><input id="first" name="first-name" autocomplete="given-name" required></div><div class="field"><label for="last">Last name</label><input id="last" name="last-name" autocomplete="family-name" required></div></div>
<div class="field"><label for="email">Email</label><input id="email" name="email" type="email" autocomplete="email" required></div>
<div class="field"><label for="phone">Phone</label><div class="phone"><span aria-hidden="true">+61</span><input id="phone" name="phone" type="tel" autocomplete="tel-national" placeholder="412 345 678" pattern="0?([0-9]\\s?){{9}}" title="Enter an Australian number, e.g. 412 345 678" required></div></div>
<div class="row"><div class="field"><label for="where">Where to train?</label><select id="where" name="where" required><option value="">Choose one</option><option>IronOak Gym</option><option>Mobile</option><option>Mix of both</option><option>Not sure yet</option></select></div><div class="field"><label for="suburb">Your suburb</label><input id="suburb" name="suburb" autocomplete="address-level2"></div></div>
<div class="field"><label for="time">Best time to contact you (optional)</label><input id="time" name="best-time"></div>
<div class="field"><label for="msg">What would you like to work on? (optional)</label><textarea id="msg" name="message"></textarea></div><button class="btn" type="submit">Send enquiry</button></form></div></div>'''
 + f'''<section><div class="wrap narrow"><h2>What happens next</h2>{steps('Noah gets in touch to arrange a phone or in-person consultation.', 'You talk through your goals and training history.', 'You do your first session, free.')}</div></section>''')

P['thank-you'] = dict(path='/thank-you', noindex=True, title='Thanks for reaching out | Moore Movement', desc='Your enquiry has been sent.',
 body='<div class="hero"><div class="wrap narrow"><h1>Thanks, message sent!</h1><p>Your message has landed with Noah. He replies personally, usually within a day or two.</p><div class="btns"><a class="btn" href="/">Back to the site</a><a class="btn alt" href="/reviews">Read client reviews</a></div></div></div>')
P['404'] = dict(path='/404', noindex=True, title='Page not found | Moore Movement', desc='That page does not exist.',
 body='<div class="hero"><div class="wrap narrow"><h1>That page isn’t here</h1><p>It may have moved. Try one of these instead.</p><div class="btns"><a class="btn" href="/">Go to the home page</a><a class="btn alt" href="/our-services">See services</a></div></div></div>')

NAV = ['our-services', 'mobile-pt', 'ironoak', 'areas', 'about-us', 'reviews']
SERVICES = {'mobile-pt': 'Mobile Personal Training', 'ironoak': 'Personal Training at IronOak Gym'}

def schema(key, p):
    biz = {'@type': 'LocalBusiness', '@id': URL + '/#business', 'name': 'Moore Movement Personal Training', 'alternateName': 'MMPT',
        'description': 'Personal trainer in Ballarat offering 1:1 and 2:1 sessions at IronOak Gym and mobile personal training.',
        'url': URL + '/', 'telephone': TEL, 'logo': URL + '/apple-touch-icon.png', 'image': URL + '/img/og-moore-movement-pt.jpg',
        'address': {'@type': 'PostalAddress', 'streetAddress': '898 Humffray St South', 'addressLocality': 'Mount Pleasant', 'addressRegion': 'VIC', 'postalCode': '3350', 'addressCountry': 'AU'},
        'areaServed': [{'@type': 'Place', 'name': n + ', VIC'} for n in ['Ballarat'] + [s[0] for s in SUBURBS]],
        'founder': {'@type': 'Person', '@id': URL + '/about-us#noah', 'name': 'Noah Moore', 'jobTitle': 'Personal Trainer'}, 'sameAs': [u for _, u in SOCIAL]}
    if EMAIL: biz['email'] = EMAIL
    g = [biz, {'@type': 'WebPage', '@id': URL + p['path'], 'url': URL + p['path'], 'name': p['title'], 'description': p['desc'], 'about': {'@id': URL + '/#business'}, 'inLanguage': 'en-AU'}]
    if key == 'index': g.append({'@type': 'WebSite', '@id': URL + '/#website', 'url': URL + '/', 'name': 'Moore Movement Personal Training'})
    else: g.append({'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': URL + '/'}, {'@type': 'ListItem', 'position': 2, 'name': p['nav'], 'item': URL + p['path']}]})
    if key in SERVICES: g.append({'@type': 'Service', 'name': SERVICES[key], 'serviceType': 'Personal training', 'provider': {'@id': URL + '/#business'}, 'areaServed': 'Ballarat, VIC', 'url': URL + p['path']})
    return json.dumps({'@context': 'https://schema.org', '@graph': g}, ensure_ascii=False, separators=(',', ':'))

CSS = re.sub(r'\s*\n\s*', '', (ROOT / 'css/site.css').read_text())
# Google Ads tag, loaded after the page so it never slows the first view.
ADS = "<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}gtag('js',new Date());gtag('config','AW-16938612354');addEventListener('load',function(){setTimeout(function(){var s=document.createElement('script');s.async=1;s.src='https://www.googletagmanager.com/gtag/js?id=AW-16938612354';document.head.append(s)},1500)})</script>"
# The thank-you page counts an enquiry in Google Ads, and loads the tag at once so quick exits still count.
ENQUIRY = 'AW-16938612354/jMe0CMj-6NgdEILt-ow_'
ADS_THANKS = ("<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}gtag('js',new Date());gtag('config','AW-16938612354');"
              f"gtag('event','conversion',{{'send_to':'{ENQUIRY}'}})</script><script async src=\"https://www.googletagmanager.com/gtag/js?id=AW-16938612354\"></script>")

def page(key, p):
    cur = lambda k: ' aria-current="page"' if k == key else ''
    links = [f'<a href="{P[k]["path"]}"{cur(k)}>{P[k]["nav"]}</a>' for k in NAV]
    head = '<meta name="robots" content="noindex">' if p.get('noindex') else f'<link rel="canonical" href="{URL}{p["path"]}"><script type="application/ld+json">{schema(key, p)}</script>'
    foot = lambda ks: ''.join(f'<li><a href="{P[k]["path"]}">{P[k]["nav"]}</a></li>' for k in ks)
    bar = '' if key == 'contact' else f'<div class="bar"><a class="btn alt" href="tel:{TEL}">Call</a><a class="btn" href="/contact">Book free session</a></div>'
    return f'''<!DOCTYPE html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{p['title']}</title>
<meta name="description" content="{html.escape(p['desc'])}">
{head}
<meta name="google-site-verification" content="8KLfSLf85MDks-tYBMpxAEaC2N77JqFKB0ncJN6FoHU">
<meta property="og:type" content="website"><meta property="og:site_name" content="Moore Movement Personal Training"><meta property="og:locale" content="en_AU">
<meta property="og:title" content="{p['title']}"><meta property="og:description" content="{html.escape(p['desc'])}"><meta property="og:url" content="{URL}{p['path']}">
<meta property="og:image" content="{URL}/img/og-moore-movement-pt.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#BDE9FB"><link rel="icon" href="/favicon.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/baloo2.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/fonts/quicksand.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS}</style>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header><div class="wrap nav"><a href="/"><img src="/img/logo.webp" width="160" height="156" alt="Moore Movement Personal Training home"></a>
<ul>{''.join(f'<li>{l}</li>' for l in links)}</ul><a class="btn" href="/contact"{cur('contact')}>Book free session</a>
<details class="menu"><summary>Menu</summary><nav aria-label="Main">{''.join(links)}<a href="/contact"{cur('contact')}>Contact</a></nav></details></div></header>
<main id="main">
{p['body']}
</main>
<footer><div class="wrap"><div class="fcols"><div><h2>Moore Movement Personal Training</h2><p>Personal trainer in Ballarat. Sessions at IronOak Gym and mobile PT at your home.</p><p>898 Humffray St South<br>Mount Pleasant VIC 3350</p><p><a href="tel:{TEL}">{PHONE}</a>{MAIL}</p></div>
<div><h2>Training</h2><ul>{foot(['our-services', 'mobile-pt', 'ironoak', 'areas'])}</ul></div><div><h2>Moore Movement</h2><ul>{foot(['about-us', 'reviews', 'contact'])}{''.join(f'<li><a href="{u}" rel="noopener">{n}</a></li>' for n, u in SOCIAL)}</ul></div>
<div><h2>Areas</h2><ul>{''.join(f'<li><a href="/areas#{a}">{n}</a></li>' for n, a, _ in SUBURBS[:8])}<li><a href="/areas">See all areas</a></li></ul></div></div><p class="fine">© 2026 Moore Movement Personal Training. All rights reserved.</p></div></footer>
{bar}
{ADS_THANKS if key == 'thank-you' else ADS}
</body>
</html>
'''

for k, p in P.items():
    (ROOT / f'{k}.html').write_text(page(k, p), encoding='utf-8')
urls = [p['path'] for p in P.values() if not p.get('noindex')]
(ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{URL}{u}</loc><lastmod>{UPDATED}</lastmod></url>\n' for u in urls) + '</urlset>\n')
(ROOT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {URL}/sitemap.xml\n')
print('Built', len(P), 'pages')
