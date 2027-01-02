package ru.debik.portal;
import android.content.*;
import android.content.pm.*;
import android.database.*;
import android.net.Uri;
import android.os.*;
import java.io.*;
import java.net.*;
import java.util.*;
import org.json.*;
public class Updates extends ContentProvider {
 static final String BASE="https://raw.githubusercontent.com/wr8wr8/Eve-TV/debik-portal/portal/";
 static final Uri URI=Uri.parse("content://ru.debik.portal.updates/update.apk");
 static File apk(Context c){return new File(c.getCacheDir(),"update.apk");}
 public boolean onCreate(){return true;}
 public String getType(Uri u){return "application/vnd.android.package-archive";}
 public Cursor query(Uri u,String[] p,String s,String[] a,String order){return null;}
 public Uri insert(Uri u,ContentValues c){return null;}
 public int delete(Uri u,String s,String[] a){return 0;}
 public int update(Uri u,ContentValues c,String s,String[] a){return 0;}
 public ParcelFileDescriptor openFile(Uri u,String mode)throws FileNotFoundException{
  if(!URI.equals(u)||!"r".equals(mode))throw new FileNotFoundException();
  return ParcelFileDescriptor.open(apk(getContext()),ParcelFileDescriptor.MODE_READ_ONLY);
 }
 static synchronized void check(Main m,boolean manual){
  try{
   int v=m.fetch(BASE+"version.json").getInt("versionCode");
   PackageManager pm=m.getPackageManager();
   PackageInfo old=pm.getPackageInfo(m.getPackageName(),PackageManager.GET_SIGNING_CERTIFICATES);
   if(v<=old.getLongVersionCode()){if(manual)m.toast("Установлена последняя версия");return;}
   File tmp=new File(m.getCacheDir(),"pending.apk");
   URLConnection c=new URL(BASE+"Debik-Portal.apk").openConnection();c.setReadTimeout(15000);c.setConnectTimeout(8000);
   try(InputStream in=c.getInputStream();FileOutputStream o=new FileOutputStream(tmp)){
    byte[] b=new byte[32768];int total=0,n;while((n=in.read(b))>0){total+=n;if(total>100000000)throw new IOException();o.write(b,0,n);}
   }
   PackageInfo next=pm.getPackageArchiveInfo(tmp.getPath(),PackageManager.GET_SIGNING_CERTIFICATES);
   if(next==null||!old.packageName.equals(next.packageName)||next.getLongVersionCode()!=v||next.signingInfo==null||!Arrays.equals(old.signingInfo.getApkContentsSigners(),next.signingInfo.getApkContentsSigners())||!tmp.renameTo(apk(m)))throw new IOException();
   m.runOnUiThread(()->{if(!m.isFinishing()&&!m.isDestroyed()&&m.hasWindowFocus())new android.app.AlertDialog.Builder(m).setTitle("Обновить Debik Portal?").setPositiveButton("Установить",(d,i)->m.launch(new Intent(Intent.ACTION_VIEW).setDataAndType(URI,"application/vnd.android.package-archive").addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION))).setNegativeButton("Позже",null).show();});
  }catch(Exception e){if(manual)m.toast("Не удалось проверить обновление");}
 }
}
