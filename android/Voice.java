package tv.eve.remote;
import android.app.*;
import android.content.*;
import android.graphics.drawable.GradientDrawable;
import android.speech.RecognizerIntent;
import android.widget.*;
import android.text.InputFilter;
import java.util.ArrayList;

public final class Voice {
    private static final int REQUEST=7361;
    public static void add(Activity a, LinearLayout row) {
        float d=a.getResources().getDisplayMetrics().density;
        ImageButton b=new ImageButton(a);
        b.setImageResource(android.R.drawable.ic_btn_speak_now);
        b.setColorFilter(0xff142032);
        b.setScaleType(ImageView.ScaleType.FIT_CENTER);
        GradientDrawable bg=new GradientDrawable();
        bg.setShape(GradientDrawable.OVAL);
        bg.setColor(0xffb7e5ff);
        b.setBackground(bg);
        int p=Math.round(10*d);
        b.setPadding(p,p,p,p);
        b.setContentDescription("Найти фильм голосом. Удерживайте для ввода текста");
        b.setTooltipText("Голосовой поиск кино");
        int size=Math.round(48*d);
        LinearLayout.LayoutParams lp=new LinearLayout.LayoutParams(size,size);
        lp.setMarginStart(p);
        row.addView(b,lp);
        b.setOnClickListener(v->{
            Intent i=new Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH)
                .putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL,RecognizerIntent.LANGUAGE_MODEL_FREE_FORM)
                .putExtra(RecognizerIntent.EXTRA_LANGUAGE,"ru-RU")
                .putExtra(RecognizerIntent.EXTRA_PROMPT,"Что посмотрим? Назовите фильм или сериал")
                .putExtra(RecognizerIntent.EXTRA_MAX_RESULTS,1);
            try {a.startActivityForResult(i,REQUEST);}
            catch(ActivityNotFoundException|SecurityException e){manual(a);}
        });
        b.setOnLongClickListener(v->{manual(a);return true;});
    }
    private static void manual(Activity a){
        EditText t=new EditText(a);
        t.setHint("Например, сериал Гарри Поттер");
        t.setSingleLine(true);
        t.setFilters(new InputFilter[]{new InputFilter.LengthFilter(180)});
        new AlertDialog.Builder(a).setTitle("Что посмотрим?").setView(t)
            .setPositiveButton("Найти",(d,w)->send(a,t.getText().toString()))
            .setNegativeButton("Отмена",null).show();
    }
    public static void result(Activity a,int request,int result,Intent data){
        if(request!=REQUEST||result!=Activity.RESULT_OK)return;
        ArrayList<String> items=data==null?null:data.getStringArrayListExtra(RecognizerIntent.EXTRA_RESULTS);
        if(items==null||items.isEmpty()){manual(a);return;}
        send(a,items.get(0));
    }
    private static void send(Activity a,String value){
        String text=value==null?"":value.trim();
        if(text.isEmpty()||text.length()>180){Radio.message(a,"Введите название до 180 символов");return;}
        try {
            a.getClass().getMethod("act",String.class,Object.class).invoke(a,"watch",text);
            Radio.message(a,"Ищу на ТВ · "+text);
        } catch(Exception e){Radio.message(a,"Проверьте подключение к ТВ");}
    }
}
