import zipfile,pickle,numpy as np,cv2,time,sys
z=zipfile.ZipFile('esr.pth')
class U(pickle.Unpickler):
    def persistent_load(s,p): return p[2]
    def find_class(s,m,n):
        if n=='_rebuild_tensor_v2': return lambda st,off,size,stride,*a:np.frombuffer(z.read('archive/data/'+st),np.float32)[off:off+int(np.prod(size))].reshape(size)
        if n=='OrderedDict':
            from collections import OrderedDict; return OrderedDict
        if m.startswith('torch') and n.endswith('Storage'): return n
        raise pickle.UnpicklingError(m+'.'+n)
sd=U(z.open('archive/data.pkl')).load(); sd=sd.get('params_ema',sd); print(len(sd),list(sd)[:3])
import onnx; from onnx import helper as h,numpy_helper as nh,TensorProto as T
N=[];I=[]; c=[0]
def o(op,i,**k): c[0]+=1; r=f't{c[0]}'; N.append(h.make_node(op,i,[r],**k)); return r
def K(n,v): I.append(nh.from_array(np.array(v),n)); return n
for k,v in sd.items(): I.append(nh.from_array(v,k))
K('s',np.float32(.2)); K('sc',np.array([1,1,2,2],np.float32))
conv=lambda n,x:o('Conv',[x,n+'.weight',n+'.bias'],kernel_shape=[3,3],pads=[1]*4)
lr=lambda x:o('LeakyRelu',[x],alpha=.2)
f=conv('conv_first','x'); b=f
for i in range(23):
    r0=b
    for j in(1,2,3):
        p=f'body.{i}.rdb{j}.conv'; L=[b]
        for q in(1,2,3,4): L.append(lr(conv(p+str(q),L[0] if q==1 else o('Concat',L,axis=1))))
        b=o('Add',[o('Mul',[conv(p+'5',o('Concat',L,axis=1)),'s']),b])
    b=o('Add',[o('Mul',[b,'s']),r0])
f=o('Add',[f,conv('conv_body',b)])
for u in('conv_up1','conv_up2'): f=lr(conv(u,o('Resize',[f,'','sc'],mode='nearest',coordinate_transformation_mode='asymmetric',nearest_mode='floor')))
y=conv('conv_last',lr(conv('conv_hr',f)))
g=h.make_graph(N,'g',[h.make_tensor_value_info('x',T.FLOAT,[1,3,None,None])],[h.make_tensor_value_info(y,T.FLOAT,None)],I)
onnx.save(h.make_model(g,opset_imports=[h.make_opsetid('',17)]),'esr.onnx')
import openvino as ov
S=128;P=16
m=ov.Core().read_model('esr.onnx'); m.reshape([1,3,S+2*P,S+2*P]); m=ov.Core().compile_model(m,'CPU')
im=cv2.cvtColor(cv2.imread('orig.png'),cv2.COLOR_BGR2RGB).astype(np.float32)/255; H,W=im.shape[:2]
im=np.pad(im,((P,P+S),(P,P+S),(0,0)),'reflect'); out=np.zeros((H*4+4*S,W*4+4*S,3),np.float32); t=time.time()
for a in range(0,H,S):
    for b in range(0,W,S):
        r=m(im[a:a+S+2*P,b:b+S+2*P].transpose(2,0,1)[None])[0][0].transpose(1,2,0); out[a*4:(a+S)*4,b*4:(b+S)*4]=r[P*4:-P*4,P*4:-P*4]
    print(a,int(time.time()-t),flush=True)
cv2.imwrite('gross.png',cv2.cvtColor((np.clip(out[:H*4,:W*4],0,1)*255+.5).astype(np.uint8),cv2.COLOR_RGB2BGR))
