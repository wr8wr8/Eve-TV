package ru.debik.portal;
import android.app.*;
import android.os.*;
import android.content.*;
import android.graphics.*;
import android.graphics.drawable.*;
import android.view.*;
import android.widget.*;
import android.bluetooth.*;
import android.net.Uri;
import android.media.AudioManager;
import org.json.*;
import java.util.*;
import java.net.*;
import java.io.*;

public class Main extends Activity {
 LinearLayout root,line; SharedPreferences prefs; int screen;
 String weather="Красноярск", forecast="Обновляю прогноз…";
 TextView info; Tv tv;
 int[] colors={0xff394a97,0xff78365e,0xff10655f,0xff814125,0xff533a91,0xff215372};
 public void onCreate(Bundle b){
  super.onCreate(b);prefs=getSharedPreferences("portal",0);tv=new Tv(this);
  root=new LinearLayout(this){protected void onDraw(Canvas c){
   Paint p=new Paint(1);p.setColor(0x129daafe);p.setStyle(Paint.Style.STROKE);p.setStrokeWidth(1);
   for(int i=0;i<55;i++)c.drawCircle(getWidth()*.82f,-230,380+i*8,p);
  }};
  root.setWillNotDraw(false);root.setBackground(new GradientDrawable(GradientDrawable.Orientation.BL_TR,new int[]{0xff092a40,0xff090e20,0xff302766}));
  root.setPadding(64,43,46,48);root.setOrientation(1);setContentView(root);light(prefs.getInt("light",80));page(0);refresh();new Thread(()->Updates.check(this,false)).start();
 }
 public void onWindowFocusChanged(boolean yes){super.onWindowFocusChanged(yes);if(yes)getWindow().getDecorView().setSystemUiVisibility(5894);}
 public void onBackPressed(){if(screen!=0)page(screen==1?0:1);}
 void toast(String s){runOnUiThread(()->Toast.makeText(this,s,Toast.LENGTH_LONG).show());}
 TextView label(String t,int size){TextView v=new TextView(this);v.setText(t);v.setTextColor(Color.WHITE);v.setTextSize(size);v.setGravity(16);return v;}
 void row(int h){line=new LinearLayout(this);root.addView(line,-1,h);}
 Typeface symbols;
 View emblem(String title){
  String asset=null,code="";
  switch(title){
   case "EVE TV":asset="eve.png";break;
   case "Настройки":asset="settings.png";break;
   case "Погода":code="";break;
   case "Bluetooth":code="";break;
   case "Кино":code="";break;
   case "Музыка":code="";break;
   case "Приложения":code="";break;
   case "Wi-Fi":code="";break;
   case "Обновления":code="";break;
   case "Сбер":case "Debik Portal":code="";break;
   default:return null;
  }
  try{
   ImageView iv=new ImageView(this);
   if(title.equals("Музыка"))iv.setImageDrawable(getPackageManager().getApplicationIcon("ru.yandex.music"));
   else if(title.equals("Сбер"))iv.setImageDrawable(getPackageManager().getApplicationIcon("ru.sberdevices.starlauncher"));
   else if(asset!=null){try(InputStream in=getAssets().open(asset)){iv.setImageBitmap(BitmapFactory.decodeStream(in));}}
   else throw new IOException();
   return iv;
  }catch(Exception e){
   TextView icon=label(code,58);icon.setGravity(Gravity.CENTER);
   if(symbols==null)symbols=Typeface.createFromAsset(getAssets(),"icons.ttf");
   icon.setTypeface(symbols);return icon;
  }
 }
 void tile(String title,String sub,int n,Runnable r){
  LinearLayout b=new LinearLayout(this);b.setOrientation(1);b.setGravity(16);b.setPadding(28,0,20,0);
  GradientDrawable g=new GradientDrawable(GradientDrawable.Orientation.LEFT_RIGHT,new int[]{0xff171e35,colors[n]});g.setCornerRadius(23);
  b.setBackground(new RippleDrawable(android.content.res.ColorStateList.valueOf(0x55ffffff),g,null));
  b.setFocusable(true);b.setOnFocusChangeListener((v,f)->g.setStroke(f?3:0,Color.WHITE));b.setOnClickListener(v->r.run());
  LinearLayout copy=new LinearLayout(this);copy.setOrientation(1);b.setOrientation(0);
  TextView head=label(title,25);head.setTypeface(Typeface.DEFAULT_BOLD);copy.addView(head);TextView s=label(sub,16);s.setTextColor(0xffcbd4eb);s.setPadding(0,7,0,0);copy.addView(s);b.addView(copy,new LinearLayout.LayoutParams(0,-2,1));
  View icon=emblem(title);if(icon!=null)b.addView(icon,70,70);
  LinearLayout.LayoutParams lp=new LinearLayout.LayoutParams(0,-1,1);lp.setMargins(0,0,18,16);line.addView(b,lp);
 }
 void launch(Intent i){try{startActivity(i);}catch(Exception e){toast("Система не открыла приложение");}}
 void music(){
  Intent i=getPackageManager().getLaunchIntentForPackage("ru.yandex.music");
  if(i==null)i=getPackageManager().getLeanbackLaunchIntentForPackage("ru.yandex.music");
  if(i==null)i=new Intent(Intent.ACTION_VIEW,Uri.parse("rustore://apps.rustore.ru/app/ru.yandex.music")).setPackage("ru.vk.store");
  launch(i);
 }
 void page(int id){
  screen=id;root.removeAllViews();row(55);
  TextView logo=label(id==0?"DEBIK   /   PORTAL":id==1?"DEBIK    ·    Выбор оболочки":"‹    Главная",20);
  logo.setOnClickListener(v->page(id>1?1:0));line.addView(logo,new LinearLayout.LayoutParams(0,-1,1));
  TextClock clock=new TextClock(this);clock.setFormat24Hour(id==1?"EEEE, d MMMM":"EEEE, d MMMM     HH:mm");clock.setFormat12Hour(clock.getFormat24Hour());clock.setTextSize(20);clock.setGravity(16);line.addView(clock, -2,-1);
  info=label(new String[]{"Выберите домашний экран",weather,"Красноярск","Настройки","EVE TV","Приложения","Сопряжение с EVE TV"}[id],36);
  if(id==1){
   row(225);LinearLayout hero=new LinearLayout(this);hero.setOrientation(1);hero.setGravity(16);
   TextClock time=new TextClock(this);time.setTextSize(84);time.setFormat24Hour("HH:mm");time.setFormat12Hour("HH:mm");time.setTextColor(Color.WHITE);
   hero.addView(time);info.setTextSize(22);hero.addView(info);line.addView(hero,new LinearLayout.LayoutParams(0,-1,1));
   String[] days=forecast.split("\n");
   if(days.length>=5)for(int k=0;k<5;k++){
    Calendar day=Calendar.getInstance(TimeZone.getTimeZone("Asia/Krasnoyarsk"));day.add(Calendar.DAY_OF_YEAR,k);
    String date=k==0?"Сегодня":day.getDisplayName(Calendar.DAY_OF_WEEK,Calendar.SHORT,new Locale("ru")).toUpperCase();
    TextView v=label(date+"\n"+days[k].substring(5).trim().replace("   …   "," / "),18);
    v.setGravity(Gravity.CENTER);v.setLineSpacing(11,1);v.setOnClickListener(x->page(2));line.addView(v,151,-1);
   }
  }else root.addView(info,-1,110);
  if(id==0){row(225);tile("Debik Portal","Погода, музыка и EVE TV",0,()->page(1));tile("Сбер","Штатный домашний экран",2,()->launch(new Intent().setClassName("ru.sberdevices.starlauncher","ru.sberdevices.starlauncher.ui.mainscreen.MainActivity")));return;}
  if(id==1){row(176);tile("Погода","Прогноз на пять дней",0,()->page(2));tile("Музыка","Яндекс Музыка",3,this::music);tile("EVE TV","Пульт и кино",4,()->page(4));
   row(176);tile("Bluetooth","Подключить телефон",2,this::bt);tile("Кино","Поиск на EVE TV",1,this::movie);tile("Настройки","Экран и подключения",5,()->page(3));}
  if(id==2){root.addView(label(forecast,21),-1,240);row(95);tile("Обновить","Красноярск",0,this::refresh);}
  if(id==3){row(140);tile("Wi-Fi","Системные настройки",0,()->launch(new Intent("android.settings.WIFI_SETTINGS")));tile("EVE TV","Сопряжение",4,()->page(6));tile("Обновления","Debik Portal 0.2",2,this::update);
   root.addView(label("Яркость экрана Debik",18),-1,48);SeekBar s=new SeekBar(this);s.setProgress(prefs.getInt("light",80));root.addView(s,-1,60);
   s.setOnSeekBarChangeListener(new SeekBar.OnSeekBarChangeListener(){public void onStartTrackingTouch(SeekBar s){}public void onStopTrackingTouch(SeekBar s){}public void onProgressChanged(SeekBar s,int i,boolean u){light(i);prefs.edit().putInt("light",i).apply();}});
   row(110);tile("Выбор оболочки","Сбер или Debik",5,()->page(0));tile("Приложения","Установленные на портале",2,()->page(5));}
  if(id==4){row(125);tile("Тише","− 5%",0,()->tv.delta(-5));tile("Пауза / Пуск","Переключить",4,()->tv.send("key","playpause"));tile("Громче","+ 5%",0,()->tv.delta(5));
   row(125);tile("Звук","Вкл. / выкл.",2,()->tv.send("key","mute"));tile("Кино","Поиск",1,this::movie);tile("Подключение","Bluetooth",5,()->page(6));}
  if(id==5){
   ScrollView scroll=new ScrollView(this);LinearLayout apps=new LinearLayout(this);apps.setOrientation(1);scroll.addView(apps);root.addView(scroll,-1,380);
   Set<String> seen=new HashSet<>();
   for(String category:new String[]{Intent.CATEGORY_LAUNCHER,Intent.CATEGORY_LEANBACK_LAUNCHER})
    for(android.content.pm.ResolveInfo a:getPackageManager().queryIntentActivities(new Intent(Intent.ACTION_MAIN).addCategory(category),0)){
     String pkg=a.activityInfo.packageName;
     if(!seen.add(pkg)||pkg.equals(getPackageName()))continue;
     Button b=new Button(this);b.setText(a.loadLabel(getPackageManager()));b.setAllCaps(false);
     b.setOnClickListener(v->launch(new Intent(Intent.ACTION_MAIN).setClassName(pkg,a.activityInfo.name).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)));
     apps.addView(b,-1,70);
    }
  }
  if(id==6)tv.list();
 }
 void light(int i){WindowManager.LayoutParams p=getWindow().getAttributes();p.screenBrightness=Math.max(0.06f,i/100f);getWindow().setAttributes(p);}
 void bt(){launch(new Intent(BluetoothAdapter.ACTION_REQUEST_DISCOVERABLE).putExtra(BluetoothAdapter.EXTRA_DISCOVERABLE_DURATION,120));}
 void movie(){ask("Фильм или сериал",s->tv.send("watch",s));}
 void ask(String title,java.util.function.Consumer<String> action){EditText e=new EditText(this);e.setSingleLine();new AlertDialog.Builder(this).setTitle(title).setView(e).setPositiveButton("Далее",(d,i)->{String s=e.getText().toString().trim();if(!s.isEmpty())action.accept(s);}).setNegativeButton("Отмена",null).show();}
 JSONObject fetch(String url)throws Exception{
  HttpURLConnection h=(HttpURLConnection)new URL(url).openConnection();h.setConnectTimeout(6000);h.setReadTimeout(8000);
  try(Scanner s=new Scanner(h.getInputStream(),"UTF-8")){return new JSONObject(s.useDelimiter("\\A").next());}finally{h.disconnect();}
 }
 void refresh(){new Thread(()->{
  String w="Красноярск",f="Нет данных. Проверьте подключение к интернету.";
  try{JSONObject j=fetch("https://api.open-meteo.com/v1/forecast?latitude=56.01&longitude=92.87&current=temperature_2m&daily=temperature_2m_max,temperature_2m_min&timezone=Asia%2FKrasnoyarsk&forecast_days=5");
   JSONObject d=j.getJSONObject("daily");w+="     "+Math.round(j.getJSONObject("current").getDouble("temperature_2m"))+"°";f="";
   for(int i=0;i<5;i++)f+=d.getJSONArray("time").getString(i).substring(5)+"      "+Math.round(d.getJSONArray("temperature_2m_min").getDouble(i))+"°   …   "+Math.round(d.getJSONArray("temperature_2m_max").getDouble(i))+"°\n";f+="Open-Meteo";
  }catch(Exception e){toast("Нет прогноза · "+e.getClass().getSimpleName());}
  final String a=w,b=f;runOnUiThread(()->{weather=a;forecast=b;if(screen==1)page(1);if(screen==2)page(2);});
 }).start();}
 void update(){new Thread(()->Updates.check(this,true)).start();}
 protected void onDestroy(){tv.close();super.onDestroy();}
}
