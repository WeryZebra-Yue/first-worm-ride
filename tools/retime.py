import json,subprocess,sys
v,j,o=sys.argv[1:4]
L=json.load(open(j)); n=len(L); FPS=60; SEG=120
parts=[];labels=[]
k=0
for a in range(0,n-1,SEG):
    b=min(a+SEG,n-1)
    w0,w1=L[a]/1000,L[b]/1000; g=(b-a)/FPS
    tempo=(w1-w0)/g
    parts.append(f"[1:a]atrim={w0:.4f}:{w1:.4f},asetpts=PTS-STARTPTS,atempo={tempo:.5f}[a{k}]");labels.append(f"[a{k}]");k+=1
fc=";".join(parts)+";"+"".join(labels)+f"concat=n={k}:v=0:a=1[aout];[0:v]setpts=N/({FPS}*TB)[vout]"
cmd=["ffmpeg","-y","-v","error","-i",v,"-i",v,"-filter_complex",fc,"-map","[vout]","-map","[aout]","-r",str(FPS),"-c:v","libx264","-preset","slow","-crf","17","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-movflags","+faststart",o]
subprocess.run(cmd,check=True)
