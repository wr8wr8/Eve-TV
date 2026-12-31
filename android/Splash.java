package tv.eve.remote;
import android.app.Activity;
import android.graphics.*;
import android.graphics.drawable.Drawable;
import android.view.*;
final class Splash extends View {
 private final Drawable logo;
 private final Paint title=new Paint(Paint.ANTI_ALIAS_FLAG);
 private final Paint bg=new Paint();
 private final IntroFrame frame=new IntroFrame();
 private final float ratio,asc,desc;
 private long last,elapsed;
 private boolean finished;
 Splash(Activity a){
  super(a);setClickable(true);setContentDescription("EVE TV");
  logo=a.getApplicationInfo().loadIcon(a.getPackageManager()).mutate();
  title.setTypeface(Typeface.DEFAULT_BOLD);title.setTextAlign(Paint.Align.CENTER);
  title.setColor(Color.WHITE);title.setTextSize(128);
  ratio=title.measureText("EVE TV")/128f;asc=title.ascent()/128f;desc=title.descent()/128f;
 }
 protected void onSizeChanged(int w,int h,int ow,int oh){
  if(w>0 && h>0)bg.setShader(new RadialGradient(w*.5f,h*.45f,Math.max(w,h)*.69f,0xff354b9e,0xff080e22,Shader.TileMode.CLAMP));
 }
 public void onWindowFocusChanged(boolean focus){
  super.onWindowFocusChanged(focus);last=0;if(focus)postInvalidateOnAnimation();
 }
 protected void onDraw(Canvas c){
  if(finished)return;
  int w=getWidth(),h=getHeight(); if(w<=0||h<=0)return;
  long now=android.os.SystemClock.uptimeMillis();
  if(hasWindowFocus()){
   if(last!=0)elapsed+=Math.min(48,Math.max(0,now-last));last=now;
  }
  boolean motion=android.animation.ValueAnimator.areAnimatorsEnabled();
  if(elapsed>=(motion?1450:500)){
   finished=true;post(()->{if(getParent() instanceof ViewGroup)((ViewGroup)getParent()).removeView(this);});return;
  }
  android.util.DisplayMetrics dm=getResources().getDisplayMetrics();
  frame.set(w,h,dm.density,dm.scaledDensity,ratio,asc,desc,motion?elapsed:800);
  bg.setAlpha(Math.round(frame.alpha*255));c.drawRect(0,0,w,h,bg);
  c.save();c.translate(frame.cx,frame.top+frame.side/2);
  float k=frame.side*frame.scale/256;c.scale(k,k);
  logo.setBounds(-128,-128,128,128);logo.setAlpha(Math.round(255*frame.alpha));logo.draw(c);c.restore();
  title.setTextSize(frame.font);title.setAlpha(Math.round(255*frame.alpha*frame.textAlpha));
  c.drawText("EVE TV",frame.cx,frame.baseline,title);
  if(hasWindowFocus())postInvalidateOnAnimation();
 }
}
