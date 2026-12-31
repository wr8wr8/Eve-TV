package tv.eve.remote;
import android.app.*;
import android.content.*;
import android.bluetooth.*;
import android.widget.*;
import android.os.*;
import java.util.UUID;
import java.net.*;
import java.io.*;
public final class Radio {
 static volatile String address;
 static void choose(Activity a,BluetoothDevice d){
  address=d.getAddress();
  a.getSharedPreferences("radio",0).edit().putString("device",address).apply();
  try{a.getClass().getMethod("connect",String.class).invoke(a,"127.0.0.1");}
  catch(Exception e){message(a,"Не удалось открыть пульт");}
 }
 static String saved(Activity a){
  String key=a.getSharedPreferences("radio",0).getString("device",null);
  if(key!=null)return key;
  if(Build.VERSION.SDK_INT>=31 && a.checkSelfPermission(PERM)!=0)return null;
  try{
   for(BluetoothDevice d:BluetoothAdapter.getDefaultAdapter().getBondedDevices()){
    if("evetv".equalsIgnoreCase(d.getName()))return d.getAddress();
    ParcelUuid[] ids=d.getUuids();
    if(ids!=null)for(ParcelUuid u:ids)if(ID.equals(u.getUuid()))key=d.getAddress();
   }
  }catch(Exception ignored){}
  return key;
 }
 static final String PERM="android.permission.BLUETOOTH_CONNECT";
 static final UUID ID=UUID.fromString("ae882173-793b-4c0a-a789-9837f2745735");
 static void message(Activity a,String msg){Toast.makeText(a,msg,Toast.LENGTH_LONG).show();}
 public static void splash(Activity a){
  address=saved(a);
  Updates.check(a);
  android.view.ViewGroup root=(android.view.ViewGroup)a.getWindow().getDecorView();
  root.addView(new Splash(a),new FrameLayout.LayoutParams(-1,-1));
 }
 public static void add(Activity a,LinearLayout group){
  group.removeAllViews(); Button b=new Button(a);b.setText("Подключиться к ТВ");b.setAllCaps(false);b.setTextSize(17);b.setTextColor(0xff171822);
  android.graphics.drawable.GradientDrawable bg=new android.graphics.drawable.GradientDrawable();
  float d=a.getResources().getDisplayMetrics().density;bg.setCornerRadius(16*d);bg.setColor(0xffb7e5ff);b.setBackground(bg);
  LinearLayout.LayoutParams lp=new LinearLayout.LayoutParams(-1,(int)(54*d));lp.setMargins(0,(int)(10*d),0,(int)(8*d));group.addView(b,0,lp);
  b.setOnClickListener(v->start(a));
 }
 public static void start(Activity a){
  if(Build.VERSION.SDK_INT>=31 && a.checkSelfPermission(PERM)!=0){a.requestPermissions(new String[]{PERM},739);return;}
  try{
   BluetoothAdapter ad=BluetoothAdapter.getDefaultAdapter();
   if(ad==null){message(a,"Bluetooth недоступен");return;}
   if(!ad.isEnabled() || ad.getBondedDevices().isEmpty()){
    new AlertDialog.Builder(a).setTitle("Сопряжение с EVE TV").setMessage("На приставке откройте «Пульт» и включите видимость. В настройках Bluetooth телефона выберите приставку, подтвердите код на обоих устройствах. Вернитесь и нажмите Bluetooth ещё раз.").setPositiveButton("Настройки Bluetooth",(q,w)->a.startActivity(new Intent(android.provider.Settings.ACTION_BLUETOOTH_SETTINGS))).setNegativeButton("Отмена",null).show();return;
   }
   BluetoothDevice[] devices=ad.getBondedDevices().toArray(new BluetoothDevice[0]);
   String[] names=new String[devices.length];
   for(int i=0;i<names.length;i++)names[i]=devices[i].getName()+" · "+devices[i].getAddress().substring(12);
   new AlertDialog.Builder(a).setTitle("EVE TV").setItems(names,(q,i)->choose(a,devices[i]))
    .setNeutralButton("Bluetooth",(q,i)->a.startActivity(new Intent(android.provider.Settings.ACTION_BLUETOOTH_SETTINGS))).show();
  }catch(Exception e){message(a,"Проверьте разрешение на устройства поблизости");}
 }
 static void copy(Socket tcp,BluetoothSocket bt,boolean up){
  try{
   InputStream in=up?tcp.getInputStream():bt.getInputStream();OutputStream out=up?bt.getOutputStream():tcp.getOutputStream();
   byte[] buf=new byte[8192];int n;while((n=in.read(buf))!=-1){out.write(buf,0,n);out.flush();}
  }catch(IOException e){}finally{try{tcp.close();}catch(Exception e){}try{bt.close();}catch(Exception e){}}
 }
 public static void dial(Socket s,SocketAddress to,int timeout)throws IOException{
  if(!((InetSocketAddress)to).getAddress().isLoopbackAddress()){throw new IOException("Bluetooth only");}
  if(address==null)throw new IOException("Select TV");
  BluetoothSocket bt=BluetoothAdapter.getDefaultAdapter().getRemoteDevice(address).createRfcommSocketToServiceRecord(ID);
  try(ServerSocket server=new ServerSocket(0,1,InetAddress.getByName("127.0.0.1"))){
   Handler deadline=new Handler(Looper.getMainLooper());
   Runnable cancel=()->{try{bt.close();}catch(IOException ignored){}};
   deadline.postDelayed(cancel,12000);
   try{bt.connect();}finally{deadline.removeCallbacks(cancel);}
   s.connect(server.getLocalSocketAddress(),timeout);server.setSoTimeout(timeout);
   Socket tcp=server.accept();if(tcp.getPort()!=s.getLocalPort()){tcp.close();throw new IOException();}
   tcp.setTcpNoDelay(true);new Thread(()->copy(tcp,bt,true)).start();new Thread(()->copy(tcp,bt,false)).start();
  }catch(IOException|RuntimeException e){bt.close();throw e;}
 }
}
