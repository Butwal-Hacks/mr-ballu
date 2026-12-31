"""Motion for every scene. CSS keyframes only; 0% of each one is the still picture.
Class names come from A() in the bear and the scenes:
br breath, ho hop, wk/wa wink, e1l/e1r ears, w0/w1 typing or waving arm, sp speech bubble, hd head, ey eye, pu pupil, mo mouth, al/ar arms, hl/hr hands, ll/lr legs, st strings."""
BASE = '''.br{animation:br 3s ease-in-out infinite}.ey{animation:ey 6s linear infinite}.sm{animation:sm 3s linear infinite}.hd{animation:hd 6s ease-in-out infinite}.wk{animation:wk 6s linear infinite}.wa{animation:wa 6s linear infinite}.e1l{animation:e1l 6s ease-in-out infinite}.e1r{animation:e1r 6s ease-in-out infinite}.sp{animation:sp 12s ease-in-out infinite}
@keyframes br{50%{transform:scale(1.008,1.016)}}
@keyframes ey{0%,38%,42%,80%,84%,100%{transform:none}40%,82%{transform:scaleY(.06)}}
@keyframes sm{0%,18%{transform:none;opacity:1}58%{transform:translateY(-15px);opacity:0}59%{transform:translateY(11px);opacity:0}100%{transform:none;opacity:1}}
@keyframes hd{0%,8%,100%{transform:none}20%,34%{transform:rotate(-6deg)}58%,72%{transform:rotate(7deg)}}
@keyframes wk{0%,58.9%,72%,100%{opacity:1}59%,71.9%{opacity:0}}
@keyframes wa{0%,58.9%,72%,100%{opacity:0}59%,71.9%{opacity:1}}
@keyframes e1l{0%,10%,34%,100%{transform:none}14%,22%{transform:translate(-10px,-14px) rotate(-22deg)}18%,26%{transform:rotate(6deg)}}
@keyframes e1r{0%,14%,58%,78%,100%{transform:none}18%,26%{transform:translate(10px,-14px) rotate(22deg)}22%{transform:rotate(-6deg)}64%,70%{transform:translate(10px,-14px) rotate(20deg)}}
@keyframes sp{0%,74%,94%,100%{transform:none;opacity:1}77%,88%{transform:scale(.2);opacity:0}91%{transform:scale(1.08);opacity:1}}
@media(prefers-reduced-motion:reduce){*{animation:none!important}}'''
TYPE = '''.K .w0{animation:wk 6s linear infinite}.K .w1{animation:wa 6s linear infinite}.K .w1 .ar{animation:ha .9s ease-in-out infinite}.K .w1 .hr{animation:hb .9s ease-in-out infinite}
@keyframes ha{50%{transform:rotate(-9deg)}}
@keyframes hb{0%,100%{transform:rotate(-14deg)}50%{transform:rotate(14deg)}}
.K .hr{animation:tap 3s ease-in-out infinite}.K .ar{animation:tapa 3s ease-in-out infinite}
@keyframes tap{0%,14%,28%,42%,56%,100%{transform:none}7%,35%{transform:rotate(-9deg)}21%,49%{transform:rotate(7deg)}}
@keyframes tapa{0%,14%,28%,42%,56%,100%{transform:none}7%,21%,35%,49%{transform:rotate(-1.2deg)}}'''
import re
CSS = dict(
 s1='''.K .hd{animation:peek 6s ease-in-out infinite}
@keyframes peek{0%,12%,78%,100%{transform:none}30%,38%{transform:translateY(150px)}46%,50%{transform:translateY(150px) rotate(-5deg)}58%,62%{transform:translateY(150px) rotate(5deg)}}''',
 s2='''.K .ho{animation:h2 6s ease-in-out infinite}.K .al{animation:f1 3s ease-in-out infinite}.K .ar{animation:f2 3s ease-in-out infinite}
@keyframes h2{0%,46%,74%,100%{transform:none}50%,70%{transform:scale(1.04,.94)}57%,63%{transform:translateY(-70px) scale(.98,1.03)}}
@keyframes f1{0%,50%,100%{transform:none}12%,37%{transform:rotate(16deg)}25%{transform:rotate(-3deg)}}
@keyframes f2{0%,50%,100%{transform:none}12%,37%{transform:rotate(-16deg)}25%{transform:rotate(3deg)}}
.K .ll{animation:wl 3s ease-in-out infinite}.K .lr{animation:wr 3s ease-in-out infinite}
@keyframes wl{0%,50%,100%{transform:none}12%,37%{transform:rotate(-13deg)}25%{transform:rotate(9deg)}}
@keyframes wr{0%,50%,100%{transform:none}62%,87%{transform:rotate(13deg)}75%{transform:rotate(-9deg)}}''',
 s3='''.K .lr{animation:ki 1.5s ease-in-out infinite}
@keyframes ki{50%{transform:rotate(-24deg)}}
.K .al{animation:pr 3s ease-in-out infinite}.K .ky{animation:ky 3s linear infinite}.K .kc{animation:kc 3s linear infinite}.K .mk{animation:mk 3s linear infinite}.K .cl{animation:cl 3s linear infinite}
@keyframes pr{0%,30%,84%,100%{transform:none}50%,70%{transform:rotate(11deg)}}
@keyframes ky{0%,32%,82%,100%{transform:none}38%,78%{transform:translateY(-5px)}}
@keyframes kc{0%,32%,82%,100%{fill:#ffc93f}38%,78%{fill:#f4ead2}}
@keyframes mk{0%,18%,86%,100%{transform:none;opacity:1}30%{transform:scale(1.3);opacity:0}31%,80%{transform:scale(.6);opacity:0}}
@keyframes cl{0%,36%{transform:none;opacity:1}44%{transform:none;opacity:0}45%,82%{transform:scaleX(0);opacity:0}83%{transform:scaleX(0);opacity:1}100%{transform:none;opacity:1}}''',
 s4='''.K .hd{animation:fo 6s ease-in-out infinite}.K .pu{animation:pu 6s ease-in-out infinite}.K .ll{animation:sw 3s ease-in-out infinite}.K .lr{animation:sx 3s ease-in-out infinite}
@keyframes fo{0%,20%,100%{transform:none}42%,60%{transform:rotate(6deg)}80%{transform:rotate(-3deg)}}
@keyframes pu{0%,20%,72%,100%{transform:none}42%,60%{transform:translateX(10px)}}
@keyframes sw{25%{transform:rotate(8deg)}75%{transform:rotate(-6deg)}}
@keyframes sx{25%{transform:rotate(6deg)}75%{transform:rotate(-8deg)}}''',
 s5=TYPE,
 s6='''.K .ho{animation:h6 6s ease-in-out infinite}
@keyframes h6{0%,46%,74%,100%{transform:none}50%,70%{transform:scale(1.04,.94)}57%,63%{transform:translateY(-26px) scale(.98,1.03)}}
.K .fl{animation:fl 3s ease-in-out infinite}
@keyframes fl{33%{transform:skewY(-1.6deg)}66%{transform:skewY(1.6deg)}}''',
 s7='''.K .ho{animation:h7 6s ease-in-out infinite}.K .pj{animation:pj 3s ease-in-out infinite}
@keyframes h7{0%,46%,74%,100%{transform:none}50%,70%{transform:scale(1.04,.94)}57%,63%{transform:translateY(-46px) scale(.98,1.03)}}
@keyframes pj{0%,50%,64%,78%,92%,100%{transform:none}57%,71%,85%{transform:translateY(-13px)}}
.K .al{animation:wv 3s ease-in-out infinite}.K .hl{animation:wh 3s ease-in-out infinite}.K .pa{animation:pa 3s ease-in-out infinite}
@keyframes wv{0%,70%,100%{transform:none}12%,36%,60%{transform:rotate(-12deg)}24%,48%{transform:rotate(8deg)}}
@keyframes wh{0%,70%,100%{transform:none}12%,36%,60%{transform:rotate(-20deg)}24%,48%{transform:rotate(20deg)}}
@keyframes pa{0%,44%,100%{transform:none}58%,86%{transform:rotate(34deg)}72%{transform:rotate(-12deg)}}''',
 s8='''.K .ho{animation:h8 12s ease-in-out infinite}
@keyframes h8{0%,76%,92%,100%{transform:none}80%,87%{transform:translateY(480px)}90%{transform:translateY(-26px)}}
.K .hd{animation:lk 6s ease-in-out infinite}.K .pu{animation:lp 6s ease-in-out infinite}.K .rv{animation:rv 2s linear infinite}.K .dr{animation:dr 6s ease-in-out infinite}
@keyframes lk{0%,8%,100%{transform:none}28%,44%{transform:rotate(-5deg)}66%,82%{transform:rotate(7deg)}}
@keyframes lp{0%,8%,100%{transform:none}28%,44%{transform:translateX(-7px)}66%,82%{transform:translateX(15px)}}
@keyframes rv{to{stroke-dashoffset:-36}}
@keyframes dr{50%{transform:translateX(22px)}}''',
 s9='''.K .ho{animation:h9 6s ease-in-out infinite}
@keyframes h9{25%{transform:rotate(-2.5deg)}75%{transform:rotate(2.5deg)}}
.K .c1{animation:c1 6s linear infinite}.K .c2{animation:c2 6s linear infinite}.K .he{animation:he 6s linear infinite}.K .ro{animation:ro .3s linear infinite}
@keyframes c1{to{transform:translateX(-200px)}}
@keyframes c2{to{transform:translateX(-240px)}}
@keyframes he{0%{transform:none}69%{transform:translate(530px,-10px)}69.01%{transform:translate(-238px,8px)}100%{transform:none}}
@keyframes ro{50%{transform:scaleX(.3)}}''',
 s10='''.K .ho{animation:h0 6s ease-in-out infinite}.K .ll{animation:k1 1.5s ease-in-out infinite}.K .lr{animation:k2 1.5s ease-in-out infinite}
@keyframes h0{0%,46%,74%,100%{transform:none}50%,70%{transform:scale(1.04,.94)}57%,63%{transform:translateY(-40px) scale(.98,1.03)}}
@keyframes k1{50%{transform:rotate(-16deg)}}
@keyframes k2{50%{transform:rotate(16deg)}}
.K .t0{animation:tw 3s ease-in-out infinite}.K .t1{animation:tw 2s ease-in-out infinite}.K .t2{animation:tw 6s ease-in-out infinite}.K .ea{animation:ea 12s linear infinite}
@keyframes tw{50%{opacity:.15}}
@keyframes ea{to{transform:translateX(-300px)}}''',
 sa='''.K .br{animation:sb 6s ease-in-out infinite}.K .hd{animation:nod 6s ease-in-out infinite}.K .zz{animation:zz 6s linear infinite}
@keyframes sb{50%{transform:scale(1.014,1.024)}}
@keyframes nod{50%{transform:translateY(16px) rotate(-3deg)}}
@keyframes zz{0%,20%{transform:none;opacity:1}55%{transform:translate(8px,-26px);opacity:0}56%{transform:translate(-8px,22px) scale(.6);opacity:0}85%,100%{transform:none;opacity:1}}''',
 sb='''.K .al{animation:xl 6s ease-in-out infinite}.K .ar{animation:xr 6s ease-in-out infinite}.K .mo{animation:yw 6s ease-in-out infinite}.K .hd{animation:xh 6s ease-in-out infinite}
@keyframes xl{0%,10%,100%{transform:none}35%{transform:rotate(9deg)}65%{transform:rotate(-13deg)}}
@keyframes xr{0%,10%,100%{transform:none}35%{transform:rotate(-9deg)}65%{transform:rotate(13deg)}}
@keyframes yw{0%,10%,100%{transform:none}35%{transform:scale(1.2,1.3)}60%,75%{transform:scale(.8,.3)}}
@keyframes xh{0%,10%,100%{transform:none}35%{transform:rotate(-4deg) translateY(-8px)}65%{transform:rotate(5deg) translateY(6px)}}''',
 sc=TYPE+'''.K .st{animation:st 3s ease-in-out infinite}
@keyframes st{0%,100%{transform:none}25%{transform:rotate(9deg)}75%{transform:rotate(-9deg)}}''',
 sd=TYPE+'''.K .gl{animation:gl 3s ease-in-out infinite}
@keyframes gl{50%{transform:scale(1.14);opacity:.55}}''',
 se='''.K .jp{animation:jp 3s infinite}.K .ll{animation:jl 3s ease-in-out infinite}.K .lr{animation:jr 3s ease-in-out infinite}.K .al{animation:ja 3s ease-in-out infinite}.K .sh{animation:sh 3s ease-in-out infinite}.K .mk{animation:bu 3s ease-out infinite}.K .ea1{animation:e1 3s linear infinite}.K .ea2{animation:e2 3s linear infinite}
@keyframes jp{0%,8%,100%{transform:none;animation-timing-function:ease-in}28%{transform:translateY(104px)}36%{transform:translateY(104px) scale(1.05,.92)}46%{transform:translateY(104px)}56%{transform:translateY(104px) scale(1.05,.92);animation-timing-function:ease-out}82%{transform:translateY(-14px)}}
@keyframes jl{0%,8%,82%,100%{transform:none}28%,56%{transform:rotate(-32deg)}}
@keyframes jr{0%,8%,82%,100%{transform:none}28%,56%{transform:rotate(5deg)}}
@keyframes ja{0%,8%,100%{transform:none}28%,56%{transform:rotate(-14deg)}82%{transform:rotate(5deg)}}
@keyframes sh{0%,8%,82%,100%{transform:none}28%,56%{transform:scale(1.35,1.2)}}
@keyframes bu{0%,6%{transform:none;opacity:1}24%{transform:scale(1.18);opacity:0}25%,60%{transform:scale(.45);opacity:0}72%{opacity:1}84%,100%{transform:none;opacity:1}}
@keyframes e1{0%,22%,66%,100%{opacity:1}24%,64%{opacity:0}}
@keyframes e2{0%,22%,66%,100%{opacity:0}24%,64%{opacity:1}}''')
def _frames(k, name): return re.search(r'@keyframes %s\{.*' % name, CSS[k])[0]
# Added after the scene rules, so these win. The scenery keeps moving; a sleeping bear stops working.
LOOKS = dict(
 rest='.rest .br{animation:sb 6s ease-in-out infinite}.rest .hd{animation:nod 6s ease-in-out infinite}.rest .zz{animation:zz 6s linear infinite}.rest :is(.ho,.e1l,.e1r,.al,.ar,.hl,.hr,.ll,.lr,.pu,.ky,.kc,.mk,.cl,.pa){animation:none}'+_frames('sa', 'sb')+_frames('sa', 'nod')+_frames('sa', 'zz'),
 wake='.wake .mo{animation:yw 6s ease-in-out infinite}'+_frames('sb', 'yw'),
 joy='.joy .bm{animation:bu 3s ease-out infinite}'+_frames('se', 'bu'),
 gold='.gold .st{animation:st 3s ease-in-out infinite}'+_frames('sc', 'st'),
 glow='.glow .gl{animation:gl 3s ease-in-out infinite}'+_frames('sd', 'gl'))
def css(k): return CSS[k].replace('.K ', f'.{k} ')
