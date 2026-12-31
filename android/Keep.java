package tv.eve.remote;
import android.app.*;
import android.content.*;
import android.os.*;
import java.lang.ref.WeakReference;

public final class Keep extends Service {
    private static final Handler ui=new Handler(Looper.getMainLooper());
    private static WeakReference<Activity> owner=new WeakReference<>(null);
    private static boolean wanted,connected,started;
    private static final Recovery recovery=new Recovery();
    private static final String CHANNEL="eve_link";
    private static Object call(Object o,String name,Class<?>[] sig,Object... args)throws Exception{
        return o.getClass().getMethod(name,sig).invoke(o,args);
    }
    private static Object link(Activity a)throws Exception{return call(a,"getLink",new Class<?>[0]);}
    private static final Runnable retry=()->{
        Activity a=owner.get();
        if(!wanted||connected||a==null||a.isFinishing()||a.isDestroyed())return;
        try{call(a,"connect",new Class<?>[]{String.class},"127.0.0.1");}
        catch(Exception e){end(a);}
    };
    public static void begin(Activity a){
        ui.removeCallbacks(retry);ui.removeCallbacks(check);recovery.waiting=false;
        owner=new WeakReference<>(a);
        wanted=true;connected=false;
        if(started || (Build.VERSION.SDK_INT>=31 && a.checkSelfPermission(Radio.PERM)!=0))return;
        try{a.startForegroundService(new Intent(a,Keep.class));started=true;}
        catch(RuntimeException ignored){started=false;}
    }
    public static void received(){recovery.received();}
    public static void ready(Activity a){
        if(a!=owner.get())return;
        received();recovery.reset();connected=true;ui.removeCallbacks(retry);
    }
    public static boolean lost(Activity a){
        if(!wanted||a!=owner.get())return false;
        try{
            Object l=link(a);
            if(!"127.0.0.1".equals(call(l,"getSaved",new Class<?>[0])))return false;
            call(l,"disconnect",new Class<?>[]{boolean.class},false);
            if(connected)call(a,"pair",new Class<?>[0]);
            connected=false;
            ui.removeCallbacks(retry);
            ui.removeCallbacks(check);
            ui.postDelayed(retry,recovery.delay());
            return true;
        }catch(Exception e){return false;}
    }
    private static final Runnable check=()->{
        Activity a=owner.get();
        if(a!=null && wanted && connected && recovery.unanswered()){
            if(!lost(a))try{call(a,"leave",new Class<?>[]{boolean.class},false);}catch(Exception e){end(a);}
        }
    };
    public static void resume(Activity a){
        if(a!=owner.get()||!wanted)return;
        if(recovery.waiting){ui.removeCallbacks(retry);retry.run();return;}
        if(!started){boolean was=connected;begin(a);connected=was;}
        if(!connected){
            return;
        }
        try{
            recovery.probe();
            call(link(a),"send",new Class<?>[]{String.class,Object.class},"ping",0);
            ui.removeCallbacks(check);ui.postDelayed(check,5500);
        }catch(Exception e){lost(a);}
    }
    public static void end(Activity a){
        if(a!=owner.get())return;
        ui.removeCallbacksAndMessages(null);wanted=connected=started=false;recovery.reset();
        owner.clear();a.stopService(new Intent(a,Keep.class));
    }
    public IBinder onBind(Intent i){return null;}
    public int onStartCommand(Intent intent,int flags,int id){
        NotificationManager nm=getSystemService(NotificationManager.class);
        nm.createNotificationChannel(new NotificationChannel(CHANNEL,"Пульт",NotificationManager.IMPORTANCE_LOW));
        Intent open=getPackageManager().getLaunchIntentForPackage(getPackageName());
        open.setFlags(Intent.FLAG_ACTIVITY_SINGLE_TOP|Intent.FLAG_ACTIVITY_CLEAR_TOP);
        Notification n=new Notification.Builder(this,CHANNEL).setSmallIcon(getApplicationInfo().icon)
            .setContentTitle("EVE TV").setContentText("Пульт работает в фоне")
            .setOngoing(true).setOnlyAlertOnce(true)
            .setContentIntent(PendingIntent.getActivity(this,0,open,PendingIntent.FLAG_IMMUTABLE|PendingIntent.FLAG_UPDATE_CURRENT)).build();
        try{startForeground(702,n);}catch(RuntimeException e){started=false;stopSelf();}
        return START_NOT_STICKY;
    }
    public void onDestroy(){started=false;super.onDestroy();}
}
