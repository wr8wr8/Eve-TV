package ru.debik.portal;
import android.bluetooth.*;
import android.content.*;
import java.util.*;
import java.io.*;
import java.util.concurrent.*;
import javax.net.ssl.*;
import java.security.*;
import java.security.cert.*;
import org.json.*;
class Tv {
 final Main m;
 final ExecutorService queue=Executors.newSingleThreadExecutor();
 volatile BluetoothSocket socket; BufferedReader in; OutputStream out; int volume;
 Tv(Main a){m=a;}
 void list(){
  BluetoothAdapter a=BluetoothAdapter.getDefaultAdapter();
  if(a==null||!a.isEnabled()){m.root.addView(m.label("Включите Bluetooth в настройках Сбера",20));return;}
  m.row(120);m.tile("Поиск устройств","Системное сопряжение",5,()->m.launch(new Intent("android.bluetooth.devicepicker.action.LAUNCH")));
  for(BluetoothDevice d:a.getBondedDevices()){
   String addr=d.getAddress();
   m.row(112);m.tile(d.getName(),m.prefs.contains(addr)?"Подключить":"Сверить отпечаток и PIN",0,()->{
    if(m.prefs.contains(addr))connect(d,m.prefs.getString(addr+"fp",""),null);
    else m.ask("Отпечаток EVE TV · 12 знаков",fp->m.ask("PIN с экрана EVE TV",pin->connect(d,fp.toUpperCase(Locale.ROOT),pin)));
   });
  }
 }
 void connect(BluetoothDevice d,String fp,String pin){queue.execute(()->{
  try{
   disconnect();String addr=d.getAddress();
   socket=d.createRfcommSocketToServiceRecord(UUID.fromString("ae882173-793b-4c0a-a789-9837f2745735"));
   socket.connect();
   SSLContext ctx=SSLContext.getInstance("TLS");
   ctx.init(null,new TrustManager[]{new X509TrustManager(){
    public X509Certificate[] getAcceptedIssuers(){return new X509Certificate[0];}
    public void checkClientTrusted(X509Certificate[] c,String s)throws CertificateException{throw new CertificateException();}
    public void checkServerTrusted(X509Certificate[] c,String s)throws CertificateException{
     try{StringBuilder h=new StringBuilder();for(byte b:MessageDigest.getInstance("SHA-256").digest(c[0].getEncoded()))h.append(String.format(Locale.ROOT,"%02X",b&255));
      if(!fp.equals(h.substring(0,12)))throw new CertificateException();
     }catch(Exception e){throw new CertificateException(e);}
    }}},null);
   java.net.Socket adapter=new java.net.Socket(){
    public boolean isConnected(){return socket!=null&&socket.isConnected();}
    public InputStream getInputStream()throws IOException{return socket.getInputStream();}
    public OutputStream getOutputStream()throws IOException{return socket.getOutputStream();}
   };
   SSLSocket tls=(SSLSocket)ctx.getSocketFactory().createSocket(adapter,"eveTV",47471,true);tls.startHandshake();
   out=tls.getOutputStream();in=new BufferedReader(new InputStreamReader(tls.getInputStream(),"UTF-8"));
   write(pin==null?new JSONObject().put("op","auth").put("token",m.prefs.getString(addr,"")):new JSONObject().put("op","pair").put("value",pin));
   JSONObject ready=new JSONObject(in.readLine());if(!ready.getString("op").equals("ready"))throw new IOException();
   volume=ready.getJSONObject("state").getInt("volume");
   if(pin!=null)m.prefs.edit().putString(addr,ready.getString("token")).putString(addr+"fp",fp).apply();
   m.runOnUiThread(()->{m.page(4);m.toast("EVE TV подключена");});
  }catch(Exception e){disconnect();m.toast("Не удалось подключиться · "+e.getClass().getSimpleName());}
 });}
 void write(JSONObject j)throws Exception{out.write((j.toString()+"\n").getBytes("UTF-8"));out.flush();}
 void send(String op,Object v){queue.execute(()->command(op,v));}
 void delta(int n){queue.execute(()->command("volume",Math.max(0,Math.min(100,volume+n))));}
 void command(String op,Object v){
  if(out==null){m.toast("Сначала подключите EVE TV");return;}
  try{write(new JSONObject().put("op",op).put("value",v));write(new JSONObject().put("op","ping"));
   for(;;){JSONObject j=new JSONObject(in.readLine());String a=j.getString("op");if(a.equals("pong"))return;if(a.equals("error"))m.toast("Приставка отклонила команду");if(a.equals("state"))volume=j.getJSONObject("state").optInt("volume",volume);}
  }catch(Exception e){disconnect();m.toast("Связь с EVE TV потеряна");}
 }
 void disconnect(){out=null;try{if(socket!=null)socket.close();}catch(Exception ignored){}}
 void close(){disconnect();queue.shutdownNow();}
}
