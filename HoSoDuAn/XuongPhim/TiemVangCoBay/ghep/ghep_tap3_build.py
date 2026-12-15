# -*- coding: utf-8 -*-
import subprocess, re, os, io, sys, json

VID = "C:/Users/Admin/Pictures/XuongPhim/TiemVangCoBay/video"
OUT = os.path.dirname(os.path.abspath(__file__))
TXT = os.path.join(OUT, "txt")
os.makedirs(TXT, exist_ok=True)
N = 24
DUR = 10.026667
STEP = 9.6
XF = 0.4
TOTAL = STEP*(N-1) + DUR

# Lop 2: bang thoai chot (prompt/T3_KEHOACH.md) - moi phan tu = 1 cum thoai, theo thu tu
THOAI = {
 1:["Mày còn dám về?", "Em về lấy lại cái tên."],
 2:["Bảy năm.", "Con xin ba ngày."],
 3:["Ba ngày nữa con đi, mẹ hãy mở.", "Trong đó có một cái tên."],
 4:["Một lượng. Con trả cái con từng nhận.", "Nhà này không nhận vàng của con."],
 5:["Người nợ là tôi, không phải mày.", "Vậy anh trả đi."],
 6:["Mẹ chưa kịp giữ lại.", "Vậy con ngủ ở bàn."],
 7:["Chỗ này của tôi.", "Ba ngày thôi."],
 8:["Ai gọi mày suốt vậy?", "Khách."],
 9:["Con Mai gọi mày.", "Con biết."],
 10:["Ba năm, hai trăm sáu mươi triệu.", "Thợ như mày, tiền đâu?"],
 11:["Nói thằng Dũng, một trăm tám mươi.", "Còn ba ngày."],
 12:["Mày vay nóng cho ai?", "Cho con tôi."],
 13:["Con của con... là cháu mẹ?", "Dạ. Tụi con cưới ba năm rồi."],
 14:["Vậy tôi đẩy luôn vợ con nó đi.", "Ngồi xuống."],
 15:["Mẹ, anh Dũng có ở đó không?", "Con chưa dám nói."],
 16:["Sao dòng này trống?", "Nó không dám ghi tên nó."],
 17:[],
 18:["Mất một khay vàng.", "Lại là con."],
 19:["Khay vàng tôi bán. Biên nhận đây.", "Lần này tôi ghi tên tôi."],
 20:["Còn thiếu sáu mươi triệu.", "Nhà này không có người ngoài."],
 21:["Khỏi ba ngày. Hôm nay.", "Vô nhà tôi mà đòi."],
 22:["Đủ một trăm tám mươi.", "Giờ ghi tên con vô đây."],
 23:["Nó là em tôi."],
 24:["Mẹ ơi, con với Tôm đang ở bến xe.", "Đi, đón vợ con mày về."],
}

def speech_groups(path, nlines):
    p = subprocess.run(["ffmpeg","-hide_banner","-i",path,"-af","silencedetect=n=-32dB:d=0.35","-f","null","-"],
                       capture_output=True, text=True, errors="replace")
    ev=[]
    for m in re.finditer(r"silence_(start|end):\s*([0-9.]+)", p.stderr):
        ev.append((m.group(1), float(m.group(2))))
    # build speech intervals = complement of silences
    sil=[]; cur=None
    for k,v in ev:
        if k=="start": cur=v
        else:
            if cur is None: cur=0.0
            sil.append((cur,v)); cur=None
    if cur is not None: sil.append((cur,DUR))
    sp=[]; t=0.0
    for a,b in sil:
        if a-t > 0.05: sp.append((t,a))
        t=max(t,b)
    if DUR-t > 0.05: sp.append((t,DUR))
    if not sp or nlines==0: return []
    if nlines==1: return [(sp[0][0], sp[-1][1])]
    # split into nlines groups at the (nlines-1) largest internal gaps
    gaps=sorted(range(len(sp)-1), key=lambda i: sp[i+1][0]-sp[i][1], reverse=True)[:nlines-1]
    cuts=sorted(gaps)
    groups=[]; start=0
    for c in cuts:
        groups.append((sp[start][0], sp[c][1])); start=c+1
    groups.append((sp[start][0], sp[-1][1]))
    return groups

def wrap(s, maxc=26):
    words=s.split(); lines=[]; cur=""
    for w in words:
        t=(cur+" "+w).strip()
        if len(t)<=maxc: cur=t
        else:
            if cur: lines.append(cur)
            cur=w
    if cur: lines.append(cur)
    return lines

FONT = "arialbd.ttf"
n_tf=[0]
def tf(text):
    n_tf[0]+=1
    name="t%03d.txt"%n_tf[0]
    with io.open(os.path.join(TXT,name),"w",encoding="utf-8") as f: f.write(text)
    return "txt/"+name

def dt(text, fontsize, y, t0, t1, boxalpha):
    return ("drawtext=fontfile='%s':textfile='%s':fontsize=%d:fontcolor=white"
            ":borderw=3:bordercolor=black:box=1:boxcolor=black@%s:boxborderw=18"
            ":x=(w-text_w)/2:y=%d:enable='between(t\\,%.3f\\,%.3f)'"
            % (FONT, tf(text), fontsize, boxalpha, y, t0, t1))

draws=[]
# ---- Lop 1: chu hook C01, giay 0.0 -> 3.0 (ke hoach: 1 dong, y 180-330 tren 720 => 270-495)
hook = "Bảy năm trước, nhà này gọi nó là thằng trộm."
hl = wrap(hook, 22)
for i,l in enumerate(hl):
    draws.append(dt(l, 54, 300 + i*74, 0.0, 3.0, "0.45"))

# ---- Lop 2: phu de thoai 24 canh
report=[]
for k in range(1, N+1):
    lines = THOAI[k]
    if not lines:
        report.append((k, "khong thoai", []))
        continue
    g = speech_groups(os.path.join(VID, "T3-C%02d.mp4"%k), len(lines))
    off = (k-1)*STEP
    if len(g)!=len(lines):
        report.append((k, "KHONG KHOP (%d doan / %d cau)"%(len(g),len(lines)), g))
        continue
    report.append((k, "ok", g))
    for (a,b), text in zip(g, lines):
        t0 = off + max(0.0, a-0.15)
        t1 = off + min(STEP-0.05, b+0.35)
        wl = wrap(text, 22)
        base = 1360 if len(wl)==1 else 1300
        for i,l in enumerate(wl):
            draws.append(dt(l, 50, base + i*68, t0, t1, "0.5"))

# ---- Lop 3: chu ket C24, tu giay 5 toi het
off24 = 23*STEP
end_lines = ["Nhà này thiếu một cái tên, bảy năm.",
             "Nếu là bạn, bạn có mở cửa cho nó không?"]
y = 300
for s in end_lines:
    for l in wrap(s, 22):
        draws.append(dt(l, 54, y, off24+5.0, TOTAL, "0.45"))
        y += 74
    y += 24

# ---- filter_complex
CH = "scale=822:1460:flags=lanczos,crop=720:1280:51:0,scale=1080:1920:flags=lanczos,setsar=1,fps=24"
fc=[]
for i in range(N):
    fc.append("[%d:v]%s,format=yuv420p[v%d]"%(i,CH,i))
    fc.append("[%d:a]aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo,atrim=0:10.000000,asetpts=PTS-STARTPTS[a%d]"%(i,i))
prev_v="v0"; prev_a="a0"
for i in range(1,N):
    offs = i*STEP
    ov = "vx%d"%i; oa="ax%d"%i
    fc.append("[%s][v%d]xfade=transition=fade:duration=%.1f:offset=%.6f[%s]"%(prev_v,i,XF,offs,ov))
    fc.append("[%s][a%d]acrossfade=d=%.1f[%s]"%(prev_a,i,XF,oa))
    prev_v=ov; prev_a=oa
fc.append("[%s]%s,fade=t=in:st=0:d=0.6,fade=t=out:st=%.6f:d=0.6[vout]"%(prev_v, ",".join(draws), TOTAL-0.6))
fc.append("[%s]loudnorm=I=-16:TP=-1.5:LRA=11,afade=t=in:st=0:d=0.6,afade=t=out:st=%.6f:d=0.6[aout]"%(prev_a, TOTAL-0.6))

with io.open(os.path.join(OUT,"filter.txt"),"w",encoding="utf-8") as f:
    f.write(";".join(fc))

with io.open(os.path.join(OUT,"inputs.txt"),"w",encoding="utf-8") as f:
    for k in range(1,N+1):
        f.write("-i\n%s/T3-C%02d.mp4\n"%(VID,k))

print("TOTAL = %.6f"%TOTAL)
print("so drawtext = %d"%len(draws))
for k,st,g in report:
    print("C%02d %-28s %s"%(k,st,["%.2f-%.2f"%(a,b) for a,b in g]))
