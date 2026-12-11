import os, subprocess, shutil, glob

def find_ffmpeg():
    p = shutil.which('ffmpeg')
    if p:
        return p
    candidates = glob.glob(os.path.expandvars(r'%LOCALAPPDATA%\Microsoft\WinGet\Packages\Gyan.FFmpeg_*\ffmpeg-*\bin\ffmpeg.exe'))
    if candidates:
        return sorted(candidates)[-1]
    # fallback: common path from original machine
    fallback = r'C:\Users\jsotob\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin\ffmpeg.exe'
    if os.path.exists(fallback):
        return fallback
    raise SystemExit('No se encontró ffmpeg. Instala con: winget install Gyan.FFmpeg')

ff = find_ffmpeg()
base = os.path.dirname(os.path.abspath(__file__))
frames = os.path.join(base, 'frames')
tmp = os.path.join(base, 'tmp_anim')
os.makedirs(tmp, exist_ok=True)

# (name, duration_sec, z_start, z_end, x_expr, y_expr)
scenes = [
    ('s01.png', 25, 1.00, 1.13, "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"),
    ('s02.png', 20, 1.10, 1.00, "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"),
    ('s03.png', 20, 1.00, 1.10, "iw/2-(iw/zoom/2)-(iw*0.015*on/600)", "ih/2-(ih/zoom/2)"),
    ('s04.png', 15, 1.10, 1.00, "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"),
    ('s05.png', 15, 1.00, 1.15, "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)+(ih*0.02*on/450)"),
    ('s06.png', 20, 1.05, 1.16, "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"),
    ('s07.png', 25, 1.00, 1.08, "iw/2-(iw/zoom/2)+(iw*0.015*on/750)", "ih/2-(ih/zoom/2)"),
    ('s08.png', 20, 1.12, 1.00, "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"),
    ('s09.png', 15, 1.00, 1.10, "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"),
    ('s10.png', 15, 1.06, 1.00, "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"),
]

clips = []
for i, (name, dur, zs, ze, x, y) in enumerate(scenes):
    frames_n = dur * 30
    zexpr = f"{zs}+({ze}-{zs})*on/{frames_n}"
    out = os.path.join(tmp, f'clip{i:02d}.mp4')
    vf = (
        f"scale=7680:-2,"
        f"zoompan=z='{zexpr}':x='{x}':y='{y}':d={frames_n}:s=1920x1080:fps=30,"
        f"fade=t=in:st=0:d=0.5,fade=t=out:st={dur-0.5}:d=0.5,"
        f"format=yuv420p"
    )
    cmd = [ff, '-y', '-loop', '1', '-t', str(dur), '-i', os.path.join(frames, name),
           '-vf', vf, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23', '-an', out]
    print('rendering', name)
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print('ERR', name)
        print(r.stderr[-800:])
        raise SystemExit(1)
    clips.append(out)

listpath = os.path.join(tmp, 'list.txt')
with open(listpath, 'w', encoding='ascii') as f:
    for c in clips:
        f.write(f"file '{c.replace(os.sep, '/')}'\n")

final = os.path.join(base, 'video-01-animado.mp4')
cmd = [ff, '-y', '-f', 'concat', '-safe', '0', '-i', listpath, '-i', os.path.join(base, 'locucion.mp3'),
       '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', final]
print('concat')
r = subprocess.run(cmd, capture_output=True, text=True)
if r.returncode != 0:
    print(r.stderr[-1000:])
    raise SystemExit(1)
print('ok', os.path.getsize(final))
