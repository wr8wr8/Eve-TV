package tv.eve.remote;
public class RecoveryTest {
 public static void main(String[] args) {
    Recovery r=new Recovery();
    r.received();r.probe();assert r.unanswered();
    r.received();assert !r.unanswered();
    r.probe();assert r.unanswered();
    for(int i=0;i<10000;i++){long d=r.delay();assert d>0&&d<=10000&&r.waiting;}
    r.reset();assert !r.waiting&&r.delay()==800;
    System.out.println("reply, missed reply, 10k retries, reset PASS");
 }
}
