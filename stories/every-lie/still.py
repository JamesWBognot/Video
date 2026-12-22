import sys, os; sys.path.insert(0,'/home/user/story')
from story import LINES; import shots, kit, bpy, re
def config(w,h,n=4):
    s=bpy.context.scene; r=s.render; r.engine='CYCLES'; c=s.cycles; c.samples=n; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_quality='FAST'; c.denoising_prefilter='NONE'; c.use_adaptive_sampling=False
    c.max_bounces=4; c.diffuse_bounces=2; c.glossy_bounces=2; c.caustics_reflective=c.caustics_refractive=False; c.use_fast_gi=True; c.ao_bounces_render=1; c.seed=7
    if s.world: s.world.light_settings.distance=6
    r.use_persistent_data=True; r.resolution_x=w; r.resolution_y=h; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Punchy'; s.view_settings.exposure=.75
    r.image_settings.file_format='JPEG'; r.image_settings.quality=95
def fake(line):
    ws=line.split(); T=len(ws)*.36+.35
    def cue(w): return next(i for i,x in enumerate(ws) if x.strip('.,!?').lower()==w.lower())*.36+.05
    return T,cue
if __name__=="__main__":
    names=sys.argv[2:] ; out=sys.argv[1]; os.makedirs(out,exist_ok=True); D=dict(LINES)
    for n in names:
        n,_,fr=n.partition("@"); T,cue=fake(D[n]); kit.reset(); up=getattr(shots,n)(T,cue); config(360,640)
        for f in ([float(fr)] if fr else [.3,.9]):
            up(T*f); bpy.context.scene.render.filepath=f"{out}/{n}_{int(f*100):02d}.jpg"; bpy.ops.render.render(write_still=True)
