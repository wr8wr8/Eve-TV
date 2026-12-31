package tv.eve.remote;
final class IntroFrame {
 float cx,top,side,font,baseline,alpha,scale,textAlpha;
 static float clamp(float x){return Math.max(0,Math.min(1,x));}
 void set(int w,int h,float density,float scaled,float aspect,float ascent,float descent,long ms){
  float shortEdge=Math.min(w,h);
  side=Math.min(104*density,.28f*shortEdge);
  font=Math.min(Math.min(32*scaled,.115f*shortEdge),.78f*w/aspect);
  float gap=side*.19f;
  cx=w*.5f;
  top=(h-side-gap-(descent-ascent)*font)*.5f;
  baseline=top+side+gap-ascent*font;
  float t=clamp(ms/680f);
  scale=.64f+.36f*(1-(1-t)*(1-t)*(1-t));
  alpha=1-clamp((ms-1100)/350f);
  textAlpha=clamp((ms-180)/420f);
 }
}
