"""Write a ComfyUI /prompt request body without submitting anything."""
import argparse,json
p=argparse.ArgumentParser()
p.add_argument('file')
p.add_argument('--tile',action='store_true')
p.add_argument('--prompt')
p.add_argument('--seed',type=int,default=1729)
p.add_argument('--checkpoint',default='sd_xl_base_1.0.safetensors')
a=p.parse_args()
if not 0<=a.seed<2**64:p.error('seed outside uint64')
g={}
def node(i,kind,**inputs):
    g[str(i)]={'class_type':kind,'inputs':inputs}
    return [str(i),0]
model=node(1,'CheckpointLoaderSimple',ckpt_name=a.checkpoint)
text='seamless hand painted oak planks, top down, even diffuse color, orthographic' if a.tile else 'wooden travelling cart, curved canopy, brass lanterns, entire object, front three quarter, clearly separated wheels, clean silhouette, gray background, soft light, stylized game concept'
positive=node(2,'CLIPTextEncode',clip=['1',1],text=a.prompt or text)
negative=node(3,'CLIPTextEncode',clip=['1',1],text='text, logo, watermark, border, hard shadow, perspective distortion')
latent=node(4,'EmptyLatentImage',width=1024,height=1024,batch_size=1)
if a.tile:model=node(8,'SeamlessTile',model=model,tiling='enable',copy_model='Make a copy')
samples=node(5,'KSampler',model=model,positive=positive,negative=negative,latent_image=latent,seed=a.seed,steps=24,cfg=6.0,sampler_name='euler',scheduler='normal',denoise=1.0)
args=dict(samples=samples,vae=['1',2])
img=node(6,'CircularVAEDecode',**args,tiling='enable') if a.tile else node(6,'VAEDecode',**args)
node(7,'SaveImage',images=img,filename_prefix='GameDevNexus/tile' if a.tile else 'GameDevNexus/concept')
with open(a.file,'x',encoding='utf8') as f:json.dump({'prompt':g},f,indent=2)
