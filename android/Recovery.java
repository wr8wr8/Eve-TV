package tv.eve.remote;
// Scheduler inputs are serialized on the UI looper except for inbound frames.
final class Recovery {
    private int failures;
    private volatile long replies;
    private long beforeProbe;
    boolean waiting;
    void received(){replies++;}
    void probe(){beforeProbe=replies;}
    boolean unanswered(){return replies==beforeProbe;}
    long delay(){
        waiting=true;
        long ms=800L<<failures;
        failures=Math.min(4,failures+1);
        return Math.min(ms,10000L);
    }
    void reset(){waiting=false;failures=0;}
}
