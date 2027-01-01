"""Contact sheets of a long video before rendering (start and end of every line). usage: python3 engine_atlas/preview_wide.py L009 <out prefix>"""
import glob,os,sys
os.environ["ATLAS_LANDSCAPE"]="1"
from multiprocessing import Pool
sys.path[:0]=["engine2d","engine_atlas"]
def fr(a):
    import skia
    from PIL import Image
    from produce import load_story
    from scenes import render_spec
    k,f=a;st=load_story(glob.glob("stories_atlas/%s-*/story.py"%sys.argv[1])[0]).S[k];T=len(st[0])/15.0
    s=skia.Surface(1920,1080);render_spec(s.getCanvas(),st[1],T*f,T)
    return Image.fromarray(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[:,:,:3]).resize((480,270))
if __name__=="__main__":
    from PIL import Image
    from produce import load_story
    n=len(load_story(glob.glob("stories_atlas/%s-*/story.py"%sys.argv[1])[0]).S)
    j=[(k,f) for k in range(n) for f in ((0.05,.95) )]
    with Pool(4) as p: r=p.map(fr,j,chunksize=2)
    h=30
    for part in range(0,len(j),48):
        q=r[part:part+48];M=Image.new("RGB",(480*6,270*((len(q)+5)//6)))
        for i,im in enumerate(q): M.paste(im,(i%6*480,i//6*270))
        M.resize((2160,M.height*3//4)).save("%s_%d.png"%(sys.argv[2],part//48))
