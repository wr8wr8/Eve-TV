package tv.eve.remote;
import android.app.*;
import android.content.*;
import android.database.*;
import android.net.Uri;
import android.os.*;
import android.provider.Settings;
import java.io.*;
import java.net.*;
import java.security.*;
import org.json.*;

public final class Updates extends ContentProvider {
 private static final String REPO="wr8wr8/Eve-TV";
 private static final String MIME="application/vnd.android.package-archive";
 private static final Uri URI=Uri.parse("content://tv.eve.remote.bt.update/EVE-TV.apk");
 private static File file(Context c){return new File(c.getCacheDir(),"EVE-TV.apk");}
 private static InputStream get(String url)throws Exception{
  HttpURLConnection h=(HttpURLConnection)new URL(url).openConnection();
  h.setConnectTimeout(12000);h.setReadTimeout(20000);h.setRequestProperty("User-Agent","EVE-TV");
  if(h.getResponseCode()!=200||!"https".equals(h.getURL().getProtocol()))throw new IOException();
  return h.getInputStream();
 }
 static synchronized void fetch(Activity a)throws Exception {
  ByteArrayOutputStream buf=new ByteArrayOutputStream();
  byte[] block=new byte[16384];int n;
  try(InputStream in=get("https://api.github.com/repos/"+REPO+"/releases/latest")){
   while((n=in.read(block))!=-1){if(buf.size()>524288)throw new IOException();buf.write(block,0,n);}
  }
  JSONObject rel=new JSONObject(buf.toString("UTF-8"));
  String tag=rel.getString("tag_name");
  if(!tag.matches("v[0-9]+[.][0-9]+[.][0-9]+"))return;
  String version=tag.substring(1);
  String[] old=a.getPackageManager().getPackageInfo(a.getPackageName(),0).versionName.split("[.]");
  String[] next=version.split("[.]");
  for(int i=0;i<3;i++){
   int cmp=Integer.compare(Integer.parseInt(next[i]),Integer.parseInt(old[i]));
   if(cmp>0)break;if(cmp<0||i==2)return;
  }
  String name="EVE-TV-"+version+".apk";
  JSONArray assets=rel.getJSONArray("assets");
  String hash="";
  for(int i=0;i<assets.length();i++){
   JSONObject x=assets.getJSONObject(i);
   if(name.equals(x.getString("name")))hash=x.optString("digest");
  }
  if(!hash.matches("sha256:[a-f0-9]{64}"))return;
  MessageDigest md=MessageDigest.getInstance("SHA-256");
  File tmp=new File(a.getCacheDir(),"update.part");
  try(InputStream in=get("https://github.com/"+REPO+"/releases/download/"+tag+"/"+name);
      FileOutputStream out=new FileOutputStream(tmp)){
   int total=0;
   while((n=in.read(block))!=-1){if((total+=n)>32000000)throw new IOException();md.update(block,0,n);out.write(block,0,n);}
  }
  StringBuilder got=new StringBuilder("sha256:");
  for(byte b:md.digest())got.append(String.format("%02x",b&255));
  if(!hash.equals(got.toString()))throw new IOException();
  android.content.pm.PackageManager pm=a.getPackageManager();
  android.content.pm.PackageInfo apk=pm.getPackageArchiveInfo(tmp.getPath(),64);
  if(apk==null||!a.getPackageName().equals(apk.packageName)||!version.equals(apk.versionName)
    ||!java.util.Arrays.equals(apk.signatures,pm.getPackageInfo(a.getPackageName(),64).signatures)
    ||apk.signatures==null||!tmp.renameTo(file(a)))throw new IOException();
  a.runOnUiThread(()->{
   if(a.isDestroyed()||a.isFinishing())return;
   new AlertDialog.Builder(a).setTitle("EVE TV "+version).setMessage("Обновление загружено. Установить сейчас?")
   .setNegativeButton("Позже",null).setPositiveButton("Установить",(d,w)->{
    try{
     if(!pm.canRequestPackageInstalls()){
      a.startActivity(new Intent(Settings.ACTION_MANAGE_UNKNOWN_APP_SOURCES,Uri.parse("package:"+a.getPackageName())));
      pending=true;return;
     }
     install(a);
    }catch(Exception e){Radio.message(a,"Откройте GitHub Releases для обновления");}
   }).show();
  });
 }
 static boolean pending;
 static void install(Activity a){
  a.startActivity(new Intent(Intent.ACTION_VIEW).setDataAndType(URI,MIME).addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION));
 }
 public static void resume(Activity a){
  if(pending){pending=false;try{if(a.getPackageManager().canRequestPackageInstalls())install(a);}catch(Exception ignored){}}
 }
 static void check(Activity a){new Thread(()->{try{fetch(a);}catch(Exception ignored){}}).start();}
 public boolean onCreate(){return true;}
 public String getType(Uri uri){return MIME;}
 public ParcelFileDescriptor openFile(Uri uri,String mode)throws FileNotFoundException{
  if(!URI.equals(uri)||!"r".equals(mode))throw new FileNotFoundException();
  return ParcelFileDescriptor.open(file(getContext()),ParcelFileDescriptor.MODE_READ_ONLY);
 }
 public Cursor query(Uri u,String[] p,String s,String[] args,String order){
  MatrixCursor c=new MatrixCursor(new String[]{"_display_name","_size"});
  c.addRow(new Object[]{"EVE-TV.apk",file(getContext()).length()});return c;
 }
 public Uri insert(Uri u,ContentValues v){throw new UnsupportedOperationException();}
 public int update(Uri u,ContentValues v,String s,String[] args){return 0;}
 public int delete(Uri u,String s,String[] args){return 0;}
}
