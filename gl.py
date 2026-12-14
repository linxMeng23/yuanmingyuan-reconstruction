from ctypes import *
E=CDLL("libEGL.so.1");G=CDLL("libGL.so.1")
I=c_int;U=c_uint;F=c_float;P=c_void_p;S=c_char_p;B=c_ubyte
def fn(lib,name,ret,*types):
 x=getattr(lib,name);x.restype=ret;x.argtypes=types;return x
def init(w,h):
 disp=fn(E,"eglGetPlatformDisplay",P,U,P,P)(0x31dd,None,None)
 if not disp or not fn(E,"eglInitialize",U,P,P,P)(disp,None,None):raise RuntimeError("EGL failed")
 fn(E,"eglBindAPI",U,U)(0x30a2)
 attrs=(I*15)(0x3033,1,0x3040,8,0x3024,8,0x3023,8,0x3022,8,0x3025,24,0x3021,8,0x3038)
 d=P();n=I()
 fn(E,"eglChooseConfig",U,P,P,P,I,P)(disp,attrs,byref(d),1,byref(n))
 ctx=fn(E,"eglCreateContext",P,P,P,P,P)(disp,d,None,(I*7)(0x3098,3,0x30fb,3,0x30fd,1,0x3038))
 suf=fn(E,"eglCreatePbufferSurface",P,P,P,P)(disp,d,(I*5)(0x3057,w,0x3056,h,0x3038))
 if not fn(E,"eglMakeCurrent",U,P,P,P,P)(disp,suf,suf,ctx):raise RuntimeError("GL context failed")
def setf(name,ret,*a):globals()[name]=fn(G,"gl"+name,ret,*a)
for name,ret,sig in [
("GetString",S,[U]),("GetError",U,[]),("Enable",None,[U]),("Disable",None,[U]),("DepthMask",None,[B]),
("Viewport",None,[I,I,I,I]),("Clear",None,[U]),("ClearColor",None,[F,F,F,F]),("DrawArrays",None,[U,I,I]),
("BlendFunc",None,[U,U]),("PixelStorei",None,[U,I]),("ReadPixels",None,[I,I,I,I,U,U,P]),
("GenVertexArrays",None,[I,P]),("BindVertexArray",None,[U]),("GenBuffers",None,[I,P]),("BindBuffer",None,[U,U]),
("BufferData",None,[U,c_ssize_t,P,U]),("EnableVertexAttribArray",None,[U]),("VertexAttribPointer",None,[U,I,U,B,I,P]),
("GenTextures",None,[I,P]),("BindTexture",None,[U,U]),("TexImage2D",None,[U,I,I,I,I,I,U,U,P]),("TexParameteri",None,[U,U,I]),
("GenFramebuffers",None,[I,P]),("BindFramebuffer",None,[U,U]),("FramebufferTexture2D",None,[U,U,U,U,I]),("DrawBuffer",None,[U]),("ReadBuffer",None,[U]),("CheckFramebufferStatus",U,[U]),
("CreateShader",U,[U]),("ShaderSource",None,[U,I,P,P]),("CompileShader",None,[U]),("GetShaderiv",None,[U,U,P]),("GetShaderInfoLog",None,[U,I,P,P]),
("CreateProgram",U,[]),("AttachShader",None,[U,U]),("LinkProgram",None,[U]),("GetProgramiv",None,[U,U,P]),("GetProgramInfoLog",None,[U,I,P,P]),("UseProgram",None,[U]),
("GetUniformLocation",I,[U,S]),("Uniform1f",None,[I,F]),("Uniform1i",None,[I,I]),("Uniform2f",None,[I,F,F]),("Uniform3f",None,[I,F,F,F]),("UniformMatrix4fv",None,[I,I,B,P])]:setf(name,ret,*sig)
def new(f):
 n=U();f(1,byref(n));return n.value
def program(v,f):
 p=CreateProgram()
 for mode,src in ((0x8b31,v),(0x8b30,f)):
  a=CreateShader(mode);t=S(src.encode());ShaderSource(a,1,byref(t),None);CompileShader(a)
  ok=I();GetShaderiv(a,0x8b81,byref(ok))
  if not ok.value:
   b=create_string_buffer(8192);GetShaderInfoLog(a,len(b),None,b);raise RuntimeError(b.value.decode())
  AttachShader(p,a)
 LinkProgram(p);ok=I();GetProgramiv(p,0x8b82,byref(ok))
 if not ok.value:
  b=create_string_buffer(8192);GetProgramInfoLog(p,len(b),None,b);raise RuntimeError(b.value.decode())
 return p
def mesh(rows,point=False):
 a=new(GenVertexArrays);b=new(GenBuffers);BindVertexArray(a);BindBuffer(0x8892,b)
 widths=[3,1] if point else [3,3,3,1,1];o=0
 for i,j in enumerate(widths):
  VertexAttribPointer(i,j,0x1406,0,4*sum(widths),P(o*4));EnableVertexAttribArray(i);o+=j
 setrows(b,rows,0x88e0 if point else 0x88e4)
 return a,b
def setrows(b,rows,usage):
 BindBuffer(0x8892,b)
 ptr=rows.buffer_info()[0] if hasattr(rows,'buffer_info') else rows.ctypes.data
 BufferData(0x8892,len(rows)*4,ptr,usage)
def depth(size):
 t=new(GenTextures);BindTexture(0xde1,t)
 TexImage2D(0xde1,0,0x81a6,size,size,0,0x1902,0x1406,None)
 for k,v in [(0x2801,0x2600),(0x2800,0x2600),(0x2802,0x812f),(0x2803,0x812f)]:TexParameteri(0xde1,k,v)
 d=new(GenFramebuffers);BindFramebuffer(0x8d40,d);FramebufferTexture2D(0x8d40,0x8d00,0xde1,t,0);DrawBuffer(0);ReadBuffer(0)
 if CheckFramebufferStatus(0x8d40)!=0x8cd5:raise RuntimeError("shadow framebuffer")
 BindFramebuffer(0x8d40,0)
 return d,t
def reflection(w,h):
 textures=[new(GenTextures),new(GenTextures)]
 f=new(GenFramebuffers);BindFramebuffer(0x8d40,f)
 for i,t in enumerate(textures):
  BindTexture(0xde1,t)
  TexImage2D(0xde1,0,0x8058 if not i else 0x81a6,w,h,0,0x1908 if not i else 0x1902,0x1401 if not i else 0x1406,None)
  for k,v in [(0x2801,0x2601),(0x2800,0x2601),(0x2802,0x812f),(0x2803,0x812f)]:TexParameteri(0xde1,k,v)
  FramebufferTexture2D(0x8d40,0x8ce0 if not i else 0x8d00,0xde1,t,0)
 DrawBuffer(0x8ce0);ReadBuffer(0x8ce0)
 if CheckFramebufferStatus(0x8d40)!=0x8cd5:raise RuntimeError("reflection framebuffer")
 BindFramebuffer(0x8d40,0)
 return f,textures[0]
setf("ActiveTexture",None,U)
