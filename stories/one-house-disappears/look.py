import sys,time; sys.path.insert(0,'/home/user/series')
from town import *
def config(w,h,n=4,ex=.75):
    s=bpy.context.scene; r=s.render; r.engine='CYCLES'; c=s.cycles; c.samples=n; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_quality='FAST'; c.denoising_prefilter='NONE'; c.use_adaptive_sampling=False
    c.max_bounces=4; c.diffuse_bounces=2; c.glossy_bounces=2; c.caustics_reflective=c.caustics_refractive=False; c.use_fast_gi=True; c.ao_bounces_render=1; c.seed=7; c.use_light_tree=True; c.sample_clamp_indirect=3
    if s.world: s.world.light_settings.distance=8
    r.use_persistent_data=True; r.resolution_x=w; r.resolution_y=h; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Punchy'; s.view_settings.exposure=ex
    r.image_settings.file_format='JPEG'; r.image_settings.quality=95
if __name__=="__main__":
    k=sys.argv[1]; reset(); c=Cam(40)
    if k=="n":
        S=Street(True,gone=(7,8)); H=Hand(k=.8); H.set((-7.4,10.4,8.6),.55,.6,(0,0,pi/2)); a=Char(**PJ,at=(.6,-6),face=pi); a.pose(0); c.set((1.2,-15,3.2),(-1,6,5.2)); config(648,1152,ex=1.2)
    else:
        S=Street(False,gone=(7,)); a=Char(**MOM,at=(-1,-5)); b=Char(**KID,at=(.9,-5.6)); a.pose(0); b.pose(0); c.set((0,-15,5),(0,2,2.8)); config(648,1152)
    for f in range(3): t=time.time(); bpy.context.scene.render.filepath=f"/tmp/L{k}.jpg"; bpy.ops.render.render(write_still=True); print(k,round(time.time()-t,1),flush=True)
